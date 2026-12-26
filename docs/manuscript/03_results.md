# Checks and worked results

This section summarizes what the repository's offline checks verify. It reports results of the specified checks only; it does not adjudicate the paper's scientific claims.

## Inventory and link checks

`checks/navigation.py` confirms that the issue inventory contains notes 001–075 in order, that each note appears in the issue index and page map, that the 69 reference rows match the callout records, and that `cases.md` covers topics 01–41. It requires no network access.

## Standalone worked examples

Running `python3 checks/run_checks.py` executes the offline examples, including paper-table, strategic-control, nonlocal-witness, control-extension, KBNK-census, tiger/Braess, atomic-routing, and reduced-chess checks. The runner prints each checked family and exits nonzero on a failed assertion. Selected outputs from the checked code include:

- The atomic-routing census enumerates 286 allocations; the optimal travel cost is 171/5, with tolled alternatives at costs 35 and 69/2.
- The reduced 4x4 chess census reports 30,344 draws out of 101,280 positions under ordinary rules and 3,864 out of 101,280 under the king-forward variant.
- The tiger/Braess example prints its exact rational boundary conditions for the stated parameter changes, and the Braess table separates flow, shortcut use, travel cost, and revenue rows.

These numbers describe the repository's specified finite examples and fixtures; they are not estimates of performance for the paper's full system.

## Public-record dates

`precedence-audit.md` records 2026 publication events with their sources, including the two December 17 announcements (00:57:25.842 UTC and 02:33:45.213 UTC) that both link to the same Zenodo v1.0 record. The audit distinguishes publication timestamps, metadata dates, and edit-marker limits, and notes that the earlier post's later access returned a sign-up redirect while the September and October records remained readable during the check.

## What is not verified here

The optional source-PDF checks and the optional chess-comparison checks are documented in the README and require external inputs not stored in this repository. Passing the standalone examples does not verify the core methods, the truth of the paper's broader claims, or the provenance of external data.
