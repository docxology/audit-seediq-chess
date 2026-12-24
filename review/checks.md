# Evidence and verification notes

[Page review](pages.md) · [Citation register](references.md) · [Issue register](../issues/README.md) · [Run the checks](../README.md)

## What changed after checking primary sources

**Edition of reference 46.** The six names on p. 64 match the [October 2024 version](https://arxiv.org/abs/2410.10479v1). The [May 2025 revision](https://arxiv.org/abs/2410.10479v2) adds Yu Guo. By contrast, reference 45 lists the four authors in the [auction source](https://arxiv.org/abs/2602.09455v2). Its limitation concerns the comparison of objectives, not attribution.

**Date of reference 34.** The [linked MIT file](https://ocw.mit.edu/courses/14.126-game-theory-spring-2024/mit14_126_s24_yildiz-lecture-notes.pdf) says Spring 2022 on its first page. The hosting course has a later date. The [Gittins article](https://academic.oup.com/jrsssb/article/41/2/148/7027626) and [discussion](https://academic.oup.com/jrsssb/article/41/2/164/7027609) have separate records. The combined page span can be retained if identified as such. The last pages for references 9 and 56 remain edition questions.

**Shared sources.** References 2, 3, 4 and 68 cite the same earlier work as reference 1. These records establish a public research history. They are first-party accounts of different tasks. Reference 69 is unpublished. No evaluator or source-code access is inferred. Any later evaluator report should be assessed separately for independence.

## How to read the confidence levels

Each row of the [citation register](references.md) and each entry in [callouts.json](callouts.json) carries one label from this list. The register's "Evidence consulted" column and the JSON `evidence_consulted` field describe the material read; `confidence` records how far that material was checked.

- **Identity only.** Catalog or Crossref metadata supports existence and indexed fields. It does not verify everything claimed about that publication. A mismatch in edition or pagination can have benign explanations.
- **Abstract or excerpt.** Findings are bounded by the material read. For example, the newspaper item was available via syndication. No conclusion relies on an unseen passage or original publication minute.
- **Source text.** The inspected passage can support a theorem within its hypotheses. The result does not transfer automatically to a new workload. Author–year pointers on p. 8 were resolved by author names, year and topic.
- **Independent derivation.** A public example may be verified mathematically even when an associated book chapter or article has not been read in full. The derivation cannot identify the computation that produced the article’s answer.
- **Access limits.** See [001](../issues/001.md) for the scope of the independent checks.

## Additional direct checks

| Pages | Method | Result |
|---|---|---|
| 6, 26–29, 58–59 | [Pauli checks](../checks/nonlocal_witnesses.py) and [local strategies](../checks/strategic_controls.py) | Figure 4F’s six lines commute internally. The exact stated column signs +,+,− give maximum classical agreement 8/9 over 4096 profiles. All 512 global sign grids fail. Two paired Bell states agree at every intersection. GHZ signs pass. The CHSH measurement axes are an independent completion. |
| 19–20 | [Complete finite search](../checks/paper_tables.py) | Prior wins stop expansion. The legal tree collapses to 5478 or 111973 distinct boards. At each ply of the 3×4 example the value reverses for the new mover and remaining distance drops by one. |
| 24–25, 53, 58, 60 | [Rational routing solution](../checks/paper_tables.py) | Equal user cost and equal marginal cost determine the two flow vectors. Both have positive components. Strictly increasing latencies give a unique flow. The minimum toll vector is unique under the paper’s nonnegativity and transfer conditions. |
| 35–36, 60–61 | [Rational posterior and payoff checks](../checks/paper_tables.py) and [pure responses](../checks/strategic_controls.py) | The player’s own check factor cancels before the tremble limit. All 12 beliefs, 24 continuation payoffs and support conditions pass. Both pure best-response bounds are −1/18. |
| 31, 36, 61 | [Bellman gaps](../checks/tiger_and_braess.py) and [printed values](../checks/paper_tables.py) | All ten displayed numerical cells for belief and value pass nearest-decimal tests. The policy is valid at defaults. The separate lower loss limit rounds slightly outward. |
| 37, 50 | Independent deviation in [075](../issues/075.md) | A rival quantity of 60 reduces profit at the displayed quantity of 30 to zero. The rival need not benefit. This tests a security interpretation, leaving the Nash calculation intact. |
| 43, 50 | Replicator calculation | Difference in payoffs is (2−3y)/2. Against a mutant share y the incumbent mixture 2/3 has advantage 3(2/3−y)²/2. This supplies the ESS test under the symmetric pairwise model. |

## Reproducibility

The [integrity checker](../checks/trace_review.py) extracts the supplied PDF locally with Poppler, checks its SHA-256, reconstructs the numbered groups and checks the six specified author–year mappings against the stored index. It also checks page and issue coverage. The arithmetic and external source checks are separate. No scripted presence check establishes that a citation entails a claim.

The [JSON index](callouts.json) stores each occurrence as a triple of printed page, citation form and expanded reference numbers. Repeated mentions on the same page are intentional. The human-readable register deduplicates page numbers. The register's question and confidence labels for each reference correspond to `evidence_consulted` and `confidence` in the JSON entries. No external site is needed to rerun the internal consistency checks. External editions may change independently of this snapshot.
