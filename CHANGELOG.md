# Change log

## Unreleased

- Added a worked example of a completed national annex with a matching site profile (`national/EXAMPLE/`).
- Transition guide, sections 1 and 5: Denmark now has a national text that repeats the certified power control system requirement (Executive Order 890 of 9 October 2026). Updated the Denmark row with the order and with Energinet's notified method for demand in distribution grids, read on 18 December 2026. Same change in all 23 translations, machine-assisted. Informative text only; `GP-FCC-01.md`, `GP-FCC-02.md`, the schemas, profiles and test vectors are unchanged.
- Added editor's working notes on Denmark (`national/DK/NOTES.md`). They are not a national annex and no Danish body has issued or reviewed them.
- Recorded editor comments E-08 to E-10 from the Danish texts in `DISPOSITIONS.md`, deferred to 0.3.
- Denmark notes: added Energinet's consultation draft of terms for transmission-connected demand with temporary limited grid access (27 November 2026), read on 18 December 2026: the operator's site test, the 1-minute automatic reduction and the balancing-market obligation.

## 0.2.1 — 10 December 2026

Editorial edition. `GP-FCC-01.md`, `GP-FCC-02.md`, the schemas, profiles and test vectors are byte-identical to 0.2.

- Added the transition guide for ministries, regulators and system operators (`ADOPTION.md`) and the national annex template.
- Added translations into the 23 other official EU languages, machine-assisted and not yet reviewed, with the official EU terms (`translations/`).
- Added governance, contributing, security, citation and licence metadata files, and an automated check of the reference tests and translations.
- Rewrote the readme. Moved the repository to github.com/gridpass/standards; earlier links redirect.
- PDFs are now built per language and attached to the release instead of stored in the repository.
- Recorded editor comments on 0.2 in `DISPOSITIONS.md`, deferred to 0.3.

## 0.2 — 9 December 2026

First public working draft. Introduces S1 functional semantics, three JSON Schemas, reference profiles, verification procedures, traceability and an offline reference test suite. Hardware and site assessments remain NOT RUN. Replaces a private scoping document (0.1) with a narrower normative scope.
