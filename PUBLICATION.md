# GP-FCC publication and maintenance policy

## Edition and status

GP-FCC 0.2 is a public working draft issued by GridPass on 9 December 2026 for technical review. It is not a recognised standard, a product certificate, an approved grid code, an accredited certification scheme or permission to operate. No organisation is represented as endorsing the draft. The initial comment period closes at 23:59 UTC on 8 January 2027. Comments after that date remain welcome.

The original specification, schemas and examples are available under CC BY 4.0; original reference test code is under Apache-2.0. See LICENSE.md for exact scope and notices. The separate GridPass product implementation is not released by this repository. Third-party standards and marks retain their respective rights.

## Review process

1. Read the tagged edition and cite the requirement or clause identifier. Use the public issue template. Do not include private grid data, customer information, credentials, or vulnerabilities in public comments.
2. Record organisation or role (optional for public participation), rationale, proposed replacement wording, expected test evidence and any conflict of interest. Reviewers participate in their own capacity; participation implies no institutional endorsement.
3. Maintainers record one disposition per comment: accepted, accepted with modification, rejected with reason, or deferred with an owner and milestone. Record the related changes and tests in the public disposition log.
4. Editorial and substantive changes shall be identified separately. Changes to normative semantics require a new version, public review and new test evidence. Do not overwrite a tagged edition. Publish dated release notes and checksums.
5. Seek evidence from at least two independently developed implementations, independent technical review, a complete relevant standards crosswalk, and an assessor-reviewed system/installation test programme before advancing to 1.0. Physical tests and operator acceptance must be stated separately. A recognised standard or legally effective certification needs its own external process and authority.

## Scope of this review

Priority questions: clarity of S1 semantics; measurement and decision rules; feasibility and bounded response; separation of logical, system and site assessment; relationship with existing standards and operator requirements. The release includes 36 passing synthetic reference scenarios and 12 rejected invalid-profile cases; it includes zero verified independent implementations and no physical qualification.
