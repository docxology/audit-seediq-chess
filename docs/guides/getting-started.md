# Getting started

Independent reading notes, worked calculations, and reproducibility checks for *Game Over* v1.0 (Holt and Ovseyenko, Zenodo edition), covering 75 numbered notes, page and citation maps, and reduced chess examples.

## Setup

```bash
python3 --version  # Python 3.10+; assertions enabled (do not pass -O)
python3 -m pip install pytest pyyaml
```

## First checks

```bash
python3 -m pytest tests/ -q
```

Read [../verification.md](../verification.md) for every gate and what it proves, [../repository-standard.md](../repository-standard.md) for the repository contract, and the [documentation index](../documentation-index.md) for all documents.
