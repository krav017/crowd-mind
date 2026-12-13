# tools

## Purpose

`validate.py` checks the tree, frontmatter, links, required fields and grade rules. `build_index.py` regenerates INDEX, LEDGER, BIBLIOGRAPHY, CASES, GLOSSARY and README counts. `stats.py` prints counts for PROGRESS.md.

```
python3 tools/build_index.py
python3 tools/validate.py
python3 tools/stats.py
```

Requires Python 3.10+ and PyYAML.

## File template

Python scripts. Shared helpers live in `validate.py`.

Current count: 3
