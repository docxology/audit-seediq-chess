# Reading notes on *Game Over* v1.0

These notes accompany [Holt and Ovseyenko’s Zenodo edition](https://zenodo.org/records/25309463). They ask how to interpret particular passages and reproduce selected examples. Each question stands on its own.

**Scope**

The authors reserve the core methods. We have no access to them and request no disclosure. [Issue 001](issues/001.md) explains what an independent reader can check. The notes offer no overall assessment of the paper, authors or technologies.

The [publication timeline](precedence-audit.md) compares the two December 17 announcements with the same v1.0 deposit.

## Where to start

| To follow a particular… | Open |
|---|---|
| Question | [75 numbered notes](issues/README.md) |
| Passage or figure | [65 printed pages](review/pages.md) |
| Citation | [69 references and access limits](review/references.md) |
| Appendix A example | [41 topics](cases.md) |
| Dated statement | [Announcement and publication records](precedence-audit.md) |
| Calculation | [Worked checks](review/checks.md) and [review method](audit-method.md) |

## Reproduce a check

Use Python 3.10 or later with assertions enabled. The first command runs standalone examples with the standard library. The second includes the larger reduced chess census.

```sh
python3 checks/run_checks.py
python3 checks/run_checks.py --all-sizes
```

For source checks, obtain the [versioned PDF](sources/game-over-v1.0/README.md) separately and install Poppler’s `pdftotext`. For the optional chess comparison, use the [paper-v1 archive](precedence-audit.md) and its `src/gnn_chess/models` directory. Substitute local paths below. The last command imports the comparison project's Python code.

```sh
python3 checks/run_checks.py --pdf /path/to/Seed_IQ_GameOver_v1.pdf
python3 checks/run_checks.py --models /path/to/src/gnn_chess/models
PYTHONPATH=/path/to/src python3 -B checks/oracle_scope.py
```

A passing check concerns the specified input and assertion. For corrections, identify the note number, edition, page and evidence that changes the reading. Please omit confidential material.

## License

The notes and documentation in this repository are licensed under CC BY 4.0, and the scripts in `checks/` are licensed under the MIT License; see [LICENSE](LICENSE). The third-party *Game Over* v1.0 PDF is all rights reserved and is not covered by these licenses.

## Documentation

The repository-standard documentation lives under [docs/](docs/README.md),
including the [documentation index](docs/documentation-index.md), the
[verification guide](docs/verification.md), the [manuscript sources](docs/manuscript/README.md),
and the [API index for the checks scripts](docs/api/index.md). The review method
is in [audit-method.md](audit-method.md); the page, reference, and case maps are
linked from the table above.

## Tests and checks

The test suite runs offline with assertions enabled:

```sh
python3 -m pip install pytest pyyaml
python3 -m pytest tests/ -q
python3 checks/run_checks.py
```

The tests validate the public document inventory, the 75-note / 69-reference /
41-case consistency checks, manuscript sources, and repository metadata; see
[docs/verification.md](docs/verification.md) for every command and what it
proves. Passing checks concern the specified inputs and assertions only.

## Citation

Cite these notes using the metadata in [CITATION.cff](CITATION.cff). Notes and
documentation are CC BY 4.0; Python scripts in `checks/` are MIT-licensed. The
third-party *Game Over* v1.0 PDF is all rights reserved and is not covered.
