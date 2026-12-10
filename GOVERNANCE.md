# Governance

How GP-FCC is developed and decided. The aim is a specification that a public authority can rely on without relying on GridPass. The rules follow the criteria that EU law sets for technical specifications developed outside the formal standards bodies (Regulation (EU) No 1025/2012, Annex II), the WTO principles for standards development and the OpenStand principles.

## Principles

| Principle | How it is met here |
|---|---|
| Openness | Anyone may comment, propose text and take part in decisions. No membership, fee or agreement with GridPass is needed. |
| Consensus | A change is accepted when no sustained, reasoned objection remains. Consensus is not unanimity. No participant, GridPass included, has a casting vote on technical content. |
| Transparency | All technical discussion happens in public issues and pull requests in this repository. Every comment receives a written answer in `DISPOSITIONS.md`. |
| Balance | Review is sought from system operators, regulators, manufacturers, site owners and assessment bodies. The disposition log records the reviewer's role. |
| Maintenance | Each edition is immutable once tagged. Editions stay available permanently. |
| Availability | The specification is free to read, implement, translate and redistribute under CC BY 4.0. |
| Neutrality | Requirements describe observable behaviour, not a design. No product, protocol or GridPass service is needed to conform. |
| Quality | Every requirement has an identifier and a test or inspection. A stable edition needs independent implementations (see below). |

## Roles

- **Editor.** Keeps the text, runs the comment process, publishes editions. Today: GridPass (github.com/gridpass). The editor role passes to the hosting body when the work moves to a standards organisation.
- **Participants.** Anyone who comments or contributes.
- **National contacts.** A regulator, operator or national committee that maintains a national annex or a translation review. Listed in `national/` and `translations/README.md` once named.

## Decisions

1. A change is proposed as an issue, using the comment template, with the clause, the problem and proposed wording.
2. The proposal stays open for comment for at least 14 days; a change to a requirement, schema or test stays open at least 30 days.
3. The editor records the disposition: accepted, accepted with modification, rejected with reason, or deferred. A rejected commenter may ask for a second review by two participants from other organisations; their view is published.
4. If GridPass proposes a change, a participant from another organisation must review it before it is accepted into a stable edition.

## Editions and versions

- Editions are numbered `major.minor.patch`. A patch changes no requirement, schema or test vector. A minor edition may. A major edition marks a stable text or a break in compatibility.
- Released editions are git tags and are never altered. Corrections produce a new edition.
- Maturity: **working draft** (now) → **candidate** (comments resolved, two independent implementations under way) → **stable** (two independent implementations pass the reference tests, one installation assessed, standards crosswalk complete).
- A conformity claim always names the exact edition and profile.

## Intellectual property

- Copyright: text, schemas and examples under CC BY 4.0; test code under Apache-2.0, which includes a patent licence for the code.
- Contributions are accepted under the same licences, with a Developer Certificate of Origin sign-off (see `CONTRIBUTING.md`).
- Patents on the specification: this draft carries no patent licence for implementing the specification beyond the licences above. A royalty-free patent commitment for implementers is to be settled before the first candidate edition. Contributors are asked to disclose in the issue any patent they know to be essential to their proposal.
- "GridPass" is a trademark of its owner. "GP-FCC conformant" may be used only as GP-FCC 01, clause 11 allows.

## Route to a formal standard

The intended route is a CENELEC Workshop Agreement hosted by a national committee, followed by a Technical Specification. When a recognised body adopts the work, its text prevails and this repository continues as the open test suite. See `ADOPTION.md`, section 7.
