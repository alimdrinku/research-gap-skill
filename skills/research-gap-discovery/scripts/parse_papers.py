#!/usr/bin/env python3
"""Multi-PDF section-prioritized extractor for Research Gap Discovery (5-20 PDFs).

Works out-of-the-box with zero mandatory external dependencies (pure Python fallback),
while automatically accelerating extraction if `fitz` (PyMuPDF), `pypdf`, or `pdftotext` is installed.
"""

import argparse
import re
import shutil
import subprocess
import sys
import zlib
from pathlib import Path

DEFAULT_MAX_TOTAL_CHARS = 260_000
DEFAULT_MIN_CHARS_PER_PAPER = 8_000
DEFAULT_MAX_CHARS_PER_PAPER = 24_000

SECTION_PATTERNS = [
    ("ABSTRACT", r"(?im)^\s*(?:\d+\.?\s*)?abstract\b"),
    ("INTRO_CONTRIBUTIONS", r"(?im)^\s*(?:1\.?|I\.?)\s*introduction\b"),
    ("METHODS", r"(?im)^\s*(?:\d+\.?|[IVX]+\.?)\s*(?:method(?:ology|s)?|approach|materials\s+and\s+methods|study\s+design|trial\s+design|architecture)\b"),
    ("EXPERIMENTS_RESULTS", r"(?im)^\s*(?:\d+\.?|[IVX]+\.?)\s*(?:experiments?|evaluation|results?|clinical\s+outcomes|findings)\b"),
    ("DISCUSSION_LIMITATIONS", r"(?im)^\s*(?:\d+\.?|[IVX]+\.?)\s*(?:discussion|limitations?|threats\s+to\s+validity|future\s+work|conclusions?\s+and\s+future\s+work|conclusion)\b"),
    ("REFERENCES", r"(?im)^\s*(?:\d+\.?|[IVX]+\.?)?\s*(?:references|bibliography)\s*$"),
]


def extract_with_pymupdf(pdf_path: Path) -> str:
    import fitz  # type: ignore
    doc = fitz.open(str(pdf_path))
    pages = [page.get_text("text") for page in doc]
    doc.close()
    return "\n".join(pages)


def extract_with_pypdf(pdf_path: Path) -> str:
    try:
        from pypdf import PdfReader  # type: ignore
    except ImportError:
        from PyPDF2 import PdfReader  # type: ignore
    reader = PdfReader(str(pdf_path))
    return "\n".join((page.extract_text() or "") for page in reader.pages)


def extract_with_pdftotext(pdf_path: Path) -> str:
    res = subprocess.run(
        ["pdftotext", "-layout", str(pdf_path), "-"],
        capture_output=True,
        text=True,
        timeout=30,
        check=True,
    )
    return res.stdout


def extract_with_stdlib_fallback(pdf_path: Path) -> str:
    """Pure-Python fallback parser for uncompressed and FlateDecode PDF text streams."""
    raw = pdf_path.read_bytes()
    chunks: list[str] = []

    def decode_text_operators(stream_bytes: bytes) -> list[str]:
        found = []
        text = stream_bytes.decode("latin-1", errors="ignore")
        for match in re.finditer(r"\(([^()\\]*(?:\\.[^()\\]*)*)\)\s*Tj", text):
            s = match.group(1).replace("\\(", "(").replace("\\)", ")").replace("\\\\", "\\")
            if any(c.isalpha() for c in s):
                found.append(s)
        for arr_match in re.finditer(r"\[(.*?)\]\s*TJ", text, flags=re.DOTALL):
            inner = arr_match.group(1)
            parts = re.findall(r"\(([^()\\]*(?:\\.[^()\\]*)*)\)", inner)
            joined = "".join(p.replace("\\(", "(").replace("\)", ")") for p in parts)
            if any(c.isalpha() for c in joined):
                found.append(joined)
        return found

    chunks.extend(decode_text_operators(raw))

    for m in re.finditer(rb"stream\r?\n(.*?)\r?\nendstream", raw, flags=re.DOTALL):
        stream_data = m.group(1)
        try:
            decompressed = zlib.decompress(stream_data)
            chunks.extend(decode_text_operators(decompressed))
        except zlib.error:
            continue

    return "\n".join(chunks)


def extract_raw_text(pdf_path: Path) -> tuple[str, str]:
    try:
        return extract_with_pymupdf(pdf_path), "pymupdf"
    except Exception:
        pass
    try:
        return extract_with_pypdf(pdf_path), "pypdf"
    except Exception:
        pass
    if shutil.which("pdftotext"):
        try:
            return extract_with_pdftotext(pdf_path), "pdftotext"
        except Exception:
            pass
    return extract_with_stdlib_fallback(pdf_path), "stdlib-fallback"


def clean_text(text: str) -> str:
    text = text.replace("\x00", "")
    text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def infer_title(text: str, fallback_name: str) -> str:
    lines = [ln.strip() for ln in text.splitlines()[:25] if ln.strip()]
    filtered = [
        ln for ln in lines
        if not re.match(r"^(arxiv:|preprint|proceedings|published|copyright|http|www\.)", ln, re.I)
        and 12 <= len(ln) <= 180
    ]
    return filtered[0] if filtered else fallback_name


def extract_high_signal_sections(text: str, char_budget: int) -> str:
    ref_match = re.search(r"(?im)^\s*(?:\d+\.?|[IVX]+\.?)?\s*(?:references|bibliography)\s*$", text)
    body = text[: ref_match.start()] if ref_match and ref_match.start() > len(text) * 0.45 else text

    if len(body) <= char_budget:
        return body

    matches: list[tuple[int, str]] = []
    for label, pattern in SECTION_PATTERNS[:-1]:
        m = re.search(pattern, body)
        if m:
            matches.append((m.start(), label))

    matches.sort(key=lambda x: x[0])

    if not matches:
        head = int(char_budget * 0.65)
        tail = char_budget - head
        return body[:head] + "\n\n... [middle pages trimmed for token budget] ...\n\n" + body[-tail:]

    sections: dict[str, str] = {}
    first_pos = matches[0][0]
    sections["HEADER_FRONTMATTER"] = body[: min(first_pos, 1600)]

    for idx, (start, label) in enumerate(matches):
        end = matches[idx + 1][0] if idx + 1 < len(matches) else len(body)
        sections[label] = body[start:end].strip()

    weights = {
        "HEADER_FRONTMATTER": 0.10,
        "ABSTRACT": 0.16,
        "DISCUSSION_LIMITATIONS": 0.28,
        "EXPERIMENTS_RESULTS": 0.20,
        "METHODS": 0.16,
        "INTRO_CONTRIBUTIONS": 0.10,
    }

    assembled = []
    for key in ["HEADER_FRONTMATTER", "ABSTRACT", "INTRO_CONTRIBUTIONS", "METHODS", "EXPERIMENTS_RESULTS", "DISCUSSION_LIMITATIONS"]:
        if key not in sections or not sections[key]:
            continue
        alloc = max(400, int(char_budget * weights.get(key, 0.15)))
        chunk = sections[key]
        if len(chunk) > alloc:
            chunk = chunk[:alloc] + " ... [section trimmed]"
        assembled.append(chunk)

    combined = "\n\n".join(assembled)
    return combined[:char_budget]


def gather_pdfs(paths: list[str]) -> list[Path]:
    pdfs: list[Path] = []
    for raw_path in paths:
        p = Path(raw_path)
        if p.is_dir():
            pdfs.extend(sorted(p.glob("*.pdf")))
        elif p.is_file() and p.suffix.lower() == ".pdf":
            pdfs.append(p)
    seen = set()
    unique: list[Path] = []
    for p in pdfs:
        rp = p.resolve()
        if rp not in seen:
            seen.add(rp)
            unique.append(rp)
    return unique


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Extract high-signal sections from 5-20 research PDFs within a configurable token budget."
    )
    parser.add_argument(
        "inputs",
        nargs="+",
        help="Path(s) to PDF files or directories containing PDFs.",
    )
    parser.add_argument(
        "--max-chars",
        type=int,
        default=DEFAULT_MAX_TOTAL_CHARS,
        help=f"Total character budget across all papers (default: {DEFAULT_MAX_TOTAL_CHARS:,}).",
    )
    parser.add_argument(
        "--min-per-paper",
        type=int,
        default=DEFAULT_MIN_CHARS_PER_PAPER,
        help=f"Minimum characters allocated per paper (default: {DEFAULT_MIN_CHARS_PER_PAPER:,}).",
    )
    parser.add_argument(
        "--max-per-paper",
        type=int,
        default=DEFAULT_MAX_CHARS_PER_PAPER,
        help=f"Maximum characters allocated per paper (default: {DEFAULT_MAX_CHARS_PER_PAPER:,}).",
    )
    parser.add_argument(
        "--max-papers",
        type=int,
        default=25,
        help="Maximum number of PDFs to process in a single run (default: 25).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    pdfs = gather_pdfs(args.inputs)
    if not pdfs:
        print("Error: No PDF files found at the specified path(s).", file=sys.stderr)
        sys.exit(1)

    if len(pdfs) > args.max_papers:
        print(
            f"Warning: {len(pdfs)} PDFs detected; processing the first {args.max_papers} to preserve synthesis quality.",
            file=sys.stderr,
        )
        pdfs = pdfs[: args.max_papers]

    per_paper_budget = max(
        args.min_per_paper,
        min(args.max_per_paper, args.max_chars // len(pdfs)),
    )

    print(f"# MULTI-PAPER CORPUS DOSSIER ({len(pdfs)} PDFs | Budget: {per_paper_budget:,} chars/paper)\n")
    if len(pdfs) < 5:
        print(f"> **Note:** Only {len(pdfs)} PDF(s) provided. Cross-paper gap discovery works best with **5–20 PDFs**.\n")

    for idx, pdf_path in enumerate(pdfs, start=1):
        pid = f"P{idx}"
        raw_text, backend = extract_raw_text(pdf_path)
        cleaned = clean_text(raw_text)
        title = infer_title(cleaned, pdf_path.stem)
        extracted = extract_high_signal_sections(cleaned, per_paper_budget)

        print(f"## [{pid}] {title}")
        print(f"- **Source File:** `{pdf_path.name}`")
        print(f"- **Extractor Backend:** `{backend}` | **Raw Extracted Chars:** {len(cleaned):,}\n")
        if not extracted.strip():
            print("> **[WARNING]** No selectable text extracted (likely a scanned image-only PDF requiring OCR).\n")
        else:
            print("```text")
            print(extracted)
            print("```\n")


if __name__ == "__main__":
    main()
