# Methods

The review method is recorded in `audit-method.md`. Each numbered note separates observation from a follow-up question or test, and a note number identifies a topic without implying severity. The workflow has five steps:

1. **Locate the passage.** Use the printed page and figure or section, retaining nearby qualifications (including pages 2, 51–56, and Appendix A).
2. **Identify the evidence.** The reference register records how far each source could be read. A catalog record identifies a publication; checking an argument requires the relevant text and assumptions. A proposed thematic link may be the notes' own.
3. **Check the example.** Compare values under the same rules, units, precision, and initial state. A changed prior, payoff, rule, or information set is a sensitivity example and cannot contradict a calculation made under different assumptions.
4. **Keep the inference local.** Agreement on one example leaves the generating process unspecified. A public timestamp dates an artifact; edits to an edited post may be undated.
5. **State what could settle the question.** A page correction, worked calculation, public output, or controlled third-party observation may suffice; lack of access leaves the relevant question open.

## Reproducible checks

The default check runner uses Python 3.10 or later with assertions enabled (`python3 checks/run_checks.py`). It runs standalone examples using the standard library; `--all-sizes` adds the larger reduced chess census. Optional source checks require the separately obtained PDF and Poppler's `pdftotext`; optional chess comparison checks require a paper-v1 archive and its `src/gnn_chess/models` directory. Without those inputs the corresponding scripts are not claimed to have run.

The repository's navigation check verifies the numbered inventory and local Markdown links offline, including the 75 issue files, 69 reference rows, 41 case rows, and page-map links.
