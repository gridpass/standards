# GP-FCC 0.2 | Public working draft — request for comments

**Flexible Connection Control — vendor-neutral specification for flexible active-power import.**

9 December 2026. Published for public technical review; not adopted by a standards body. Not a product certificate, grid code, installation approval or permission to operate. No proprietary GridPass software or customer data is included. This package is designed for review by network operators, equipment manufacturers, facility engineers, assessment bodies and independent implementers.

**Initial comment period: 9 December 2026 – 8 January 2027 (inclusive).** Submit technical comments via [GitHub issues](https://github.com/w1ne/gridpass-standards/issues). See [PUBLICATION.md](PUBLICATION.md) for comment and disposition rules, and [LICENSE.md](LICENSE.md) for the licensing split.

[Download the PDF](GP-FCC-v0.2.pdf) · [Release archive](https://github.com/w1ne/gridpass-standards/releases/tag/v0.2)

## Start here

| File | Purpose |
|---|---|
| `GP-FCC-01.md` | Normative functional specification; 25 stable requirement IDs and deterministic control semantics. |
| `GP-FCC-02.md` | Normative verification and assessment procedure; seven reference procedures (physical portions NOT RUN). |
| `schemas/` | Three normative JSON Schemas for site profile, allowance and assessment result. Semantic checks are specified in GP-FCC-01. |
| `profiles/` | Complete synthetic LAB-S1-01 profile and two variants; never use as a field configuration. |
| `tests/` | Offline reference model and manually stated expected test vectors; no network or device control. |
| `examples/` | Sample canonical allowance and generated reference-run evidence. |
| `traceability.csv` | Every mandatory FCC requirement, reference tests/inspections and qualification gaps. |
| `SITE_PROFILE_CHECKLIST.md` | Operator and installation input checklist; unresolved fields block field operation. |
| `DESIGN_REFERENCES.md` | Existing specification patterns and open alignment work. |
| `PUBLICATION.md` | Review, governance and licensing policy. |
| `SHA256SUMS` | Checksums of the included source/evidence files. |

## Reproduce the reference checks

Use Python 3.10+ and the listed JSON Schema validator dependency in an isolated development environment.

```sh
python -m venv .venv
# activate the environment using the method appropriate for your OS
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py --write-report
```

Expected: **36/36 reference scenarios PASS** (23 logical, 8 observation, 5 ceiling timeline), and 12 invalid profile variants rejected. These checks are a comparison against manually specified expected outcomes, not independent product validation. The oracle assumes synthetic readiness inputs and successful persistence; it does not implement a real gateway, control loop, clock, equipment interface, cryptography or a protective path. It must not be used to control equipment.

## Scope and compatibility

This version implements the S1 conceptual contract: single connection boundary, single time-bounded allowance, fixed fallback ceiling, positive active-power import. Dynamic fallback, export control, multi-feed constraints and specific operator wire profiles are out of scope. An S1 site must independently satisfy its other electrical and safety obligations. A valid JSON document is not a valid agreement or evidence of approved site settings.

## Revision from v0.1

The previous edition was a private research/scoping document. This draft replaces its broad proposed requirement family with a narrower normative scope and concrete verification contract. It preserves separation of legal authority, physical limits, failure handling and evidence. It does not import confidential correspondence, project data, financial assumptions or implementation findings. Wider functions from v0.1 require later profiles; they are not silently claimed as implemented.

## Review status

One reference implementation executed. Zero independent implementations verified. Hardware and site tests remain NOT RUN. Full clause mapping against prEN 50763 and other applicable paid normative texts remains open. See PUBLICATION.md for gates.
