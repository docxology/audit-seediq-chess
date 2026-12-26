# Manuscript — Reading notes on *Game Over* v1.0

Sources for the reading-notes manuscript that accompanies
[Holt and Ovseyenko's Zenodo edition](https://zenodo.org/records/25309463).

## Sections

1. [Abstract](00_abstract.md)
2. [Introduction](01_introduction.md)
3. [Methods](02_methods.md)
4. [Checks and worked results](03_results.md)
5. [Scope, limits, and discussion](04_discussion.md)
6. [References](99_references.md)

Supporting files are `config.yaml` (metadata and ordered `files`),
`references.bib`, and `figures/` for figure assets. The repository's full
documentation tree is indexed in [../documentation-index.md](../documentation-index.md).

## Validate and render

```bash
python scripts/check_manuscript.py --root . --render
python scripts/check_manuscript.py --root . --check-render
```

Rendering concatenates the ordered sections to Markdown and HTML and writes a
deterministic SHA-256 `render_manifest.json` under `output/manuscript/`
(generated, git-ignored). The prose summarizes the repository's notes,
audit method, precedence audit, cases, and reproducible checks; it makes no
overall assessment of the paper, its authors, or its technologies, and it does
not reproduce the reserved core methods.
