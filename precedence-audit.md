# Dates of public records

Times are UTC in 2026. Each row describes the event recorded by its source. The September post has an edit marker. Its publication time cannot date every sentence now visible. The absence of a modification date in structured metadata leaves edit timing open. [Selected timestamp fields](announcement-evidence.json)

| Event | Time | Source and evidentiary meaning |
| --- | --- | --- |
| AIX Quantum Cybernesis v1.0 registered | Sep 22, 2026 19:34:06 | Earlier public description of representation reform, AMAC and governed quantum computing by the Game Over authors. See [054](issues/054.md) for the distinction between architecture and chess statements. |
| Seed IQ chess post | Sep 26 04:51:20.840 | [LinkedIn canonical post](https://www.linkedin.com/posts/denis-o-b61a379a_ai-seediq-checkmate-activity-7509474670924955648-Zjrk), platform datePublished. Later edited. Current text asserts a draw and describes endgame controls and fixed-point composition. Dated replies corroborate the September chess discussion |
| Seed IQ endgame match report | Oct 11 06:23:54.590 | [LinkedIn canonical post](https://www.linkedin.com/posts/denis-o-b61a379a_seediq-intelligence-quantum-activity-7514933783029006336-7sG9), platform datePublished. Current text reports 620 endgame games and tablebase agreement on 66 positions. A same-day reply cites the reported mate-timing wording. The post does not supply the underlying match data |
| Chessference software CFF date | Dec 1, 2026 | Software metadata, user-supplied release date field |
| Chess as Generative Models preprint date | Dec 3 | Cover and DataCite Issued field, date assigned to the manuscript |
| Source preparation / bound paper commits | Dec 4 16:29:41 / 16:43:25 | Git object dates that predate GitHub repository creation. Public exposure is not demonstrated by commit metadata |
| Chessference GitHub repository created | Dec 4 17:40:11 | GitHub metadata for this repository |
| Chessference release PDF asset record created | Dec 4 17:43:40 | GitHub asset event, before release publication |
| Chessference paper-v1 published | Dec 4 18:00:16 | Public GitHub release, commit 942aa1cc44fd61e5d3fdaf49eb3f7f5bc7ac96f8, PDF SHA-256 d2174cccac78b2080853ba9a13c9063505b206d4be99bb2e4003018b7216755e |
| Chessference version DOI creation/registration | Dec 4 18:02:26 | DataCite 24837996, belonging to concept 24837995 |
| Chessference large-outputs-v1 published | Dec 9 03:21:33 | GitHub release, identical PDF hash to paper-v1 |
| Chessference large-outputs-v2 published | Dec 10 00:14:19 | GitHub release, tag f56559369d557c1eecb1448dea7ec0ae9b1827ec. Its updated PDF asset was created at 00:19:43 UTC and has different SHA-256 7eef8ea9d7b3092a8176ecfcb569d4123872b92604e95169e2b6f5efd828644d. Same title date and v1 citation, but changed abstract figures (+299/382 Elo in the Dec 4 paper, +298/376 here) and rerun receipts |
| Game Over version DOI creation/registration | Dec 17 00:04:50 / 00:04:51 | DataCite 25309463, concept 25309462. Creation was Dec 16 at 16:04:50 Pacific. The record lists Dec 17 as Issued and Dec 16 as Copyrighted |
| Earlier Game Over announcement | Dec 17 00:57:25.842 | [Earlier activity](https://www.linkedin.com/posts/denis-o-b61a379a_ai-quantum-activity-7539131608855920640-oFIt) as previously captured. An author comment linked the Zenodo record at 00:58:04.660. A subsequent request returned a sign-up page. |
| Later Game Over announcement | Dec 17 02:33:45.213 | [Later activity](https://www.linkedin.com/feed/update/urn:li:activity:7539155849294811136/) · [Canonical post](https://www.linkedin.com/posts/denis-o-b61a379a_ai-quantum-activity-7539155849294811136-zIJP). An author comment linked the same record at 02:34:27.750. |

[AIX Quantum Cybernesis metadata](https://api.datacite.org/dois/10.5281/zenodo.22901503) · [Chessference release API](https://api.github.com/repos/ActiveInferenceInstitute/Active_Chessference/releases/tags/paper-v1) · [Chessference DOI metadata](https://api.datacite.org/dois/10.5281/zenodo.24837996) · [Game Over DOI metadata](https://api.datacite.org/dois/10.5281/zenodo.25309463) · [Later release v1](https://github.com/ActiveInferenceInstitute/Active_Chessference/releases/tag/large-outputs-v1) · [Later release v2](https://github.com/ActiveInferenceInstitute/Active_Chessference/releases/tag/large-outputs-v2)

## What the December announcements say

The two activities have distinct identifiers and publication times 1 hour, 36 minutes and 19.371 seconds apart. Both point to [Zenodo v1.0](https://zenodo.org/records/25309463). The file retrieved December 17 matched the [recorded PDF digest](sources/game-over-v1.0/README.md). The earlier post’s redirect leaves its current status and the reason for the redirect unknown. The September and October records remained readable during this check.

| Topic | Earlier capture | Later capture and reading question |
|---|---|---|
| Chess | Reports a draw and describes a decisive rule change. | Identifies the forward-only king restriction. Is size measured by pieces affected, directions removed, or another criterion? See [005](issues/005.md) and [059](issues/059.md). |
| Coverage | Lists examples among 41 topics. | Retains the count and highlights selected examples. The paper allows overlap. See [026](issues/026.md). |
| Routing | Discusses interventions in general terms. | Gives a 65.6% transfer reduction. In Appendix B the comparison is 155/34 versus 225/17 at the same efficient flow. The [exact check](checks/paper_tables.py) gives 59/90. Travel cost falls by 5/121 from the untolled baseline. See [019](issues/019.md) and [020](issues/020.md). |
| Coordination | Names CHSH, GHZ and magic square. | Describes shared entanglement and no communication during play. Which trial conditions were recorded? See [013](issues/013.md). |
| Continuity | Presents multiple application areas. | Describes one continuing system. What observation would distinguish retained state from a reset? See [028](issues/028.md). |

The comparison uses the text available at capture. An observation about one post does not date the first appearance of an idea. The [metadata](announcement-evidence.json) records both publication times and body hashes. A hash allows comparison with a separately held copy but cannot recover a post or establish why access changed.

## Comparisons by topic

- [045](issues/045.md) distinguishes the September publication event, the December release and the versioned deposit. These events leave the computation dates and original post wording open.
- [046](issues/046.md) and [056](issues/056.md) compare the same rook position and ply convention. [065](issues/065.md) compares material classes under specific counting rules.
- [047](issues/047.md) separates bounded planning from a starting-value proof. [048](issues/048.md) describes earlier variants with different rules.
- [049](issues/049.md) ties the rating figures to particular files. [050](issues/050.md) applies only to the pinned comparator.
- [057](issues/057.md) discusses the October match report. [058](issues/058.md) checks the placement count in the September post.

These comparisons leave questions of authorship, influence and priority beyond the listed records open.

## Comparison files

[Versioned source and sidecar ZIP](https://github.com/ActiveInferenceInstitute/Active_Chessference/releases/download/paper-v1/active_chessference_paper_v1_source_reader.zip)

The SHA-256 of the source archive used here is `886902e6fff62e0072ff266e43a2f0cc1680bc2b3dab05e704a6e1c1a45e562a`. The [table reader](checks/material_regions.py) checks each model digest before decoding it. [Run instructions](README.md)
