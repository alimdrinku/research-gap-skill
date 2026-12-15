# Contributing to Research Gap Discovery Skill

Thank you for helping researchers uncover genuinely publishable opportunities!

## Contribution Standards
1. **Zero Mandatory External Dependencies:** `skills/research-gap-discovery/scripts/parse_papers.py` must always work with the Python 3.9+ standard library (optional backends like `pypdf`, `pymupdf`, or `pdftotext` may be auto-detected when installed, never required).
2. **Strict Citation Discipline:** Every claim in prompts and templates must trace back to `[P1]`, `[P2]`, etc. Never encourage ungrounded speculation.
3. **Domain Rigor:** Additions to `references/domain-lenses.md` (such as CS/AI benchmarks or CONSORT/clinical endpoint checks) must include concrete methodological criteria.

## Running Local Validation
```bash
python3 -m py_compile skills/research-gap-discovery/scripts/parse_papers.py
python3 skills/research-gap-discovery/scripts/parse_papers.py /path/to/pdfs
```
