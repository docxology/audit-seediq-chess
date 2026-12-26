# Testing

The test suite is part of the tracked source and should run offline with real files or deterministic fixtures.

```bash
python3 -m pip install pytest pyyaml
python3 -m pytest tests/ -q
```

## Related gates

```bash
python3 checks/run_checks.py
python3 checks/run_checks.py --all-sizes
python3 checks/run_checks.py --pdf /path/to/Seed_IQ_GameOver_v1.pdf
```

See [../verification.md](../verification.md) for expected scope and
[../manuscript/README.md](../manuscript/README.md) for manuscript checks.
