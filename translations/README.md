# Translations

GP-FCC is written in English. The English text of a tagged edition is the only authoritative version. Translations exist so that authorities, operators and engineers can read and discuss the specification in their own language.

## Status

All 23 translations of edition 0.2.1 are **machine-assisted and not yet reviewed** by a native-speaking engineer. Use them to understand the specification; cite the English text in a rule, a contract or a conformity claim.

| Level | Meaning |
|---|---|
| Machine-assisted | Translated with an AI model, using the EU legal terms in `terms.json`, and checked automatically for structure. Current level of every language. |
| Reviewed | Read in full against the English text by a named native-speaking engineer. |
| National edition | Adopted by a national body, which then owns and maintains the text. |

Reviewers are listed here by language, name, organisation and edition once a review is complete. None yet.

## Rules for a translation

1. It starts with a notice, in its own language, that it is a translation of a named edition and that the English text prevails.
2. It changes words only. Requirement IDs, numbers, units, field names, and the tokens PASS, FAIL, BLOCKED, UNVERIFIED, COMPLIANT, NON_COMPLIANT, ENFORCING, FALLBACK, INHIBITED and PROTECTIVE_REQUESTED stay as in English. `tools/check_translations.py` enforces this.
3. The requirement keywords SHALL, SHALL NOT, SHOULD and MAY are rendered in capitals by the customary equivalent of the language, and clause 2.2 of GP-FCC 01 gives the English keyword in brackets.
4. Terms defined in EU law use the official wording of Directive (EU) 2019/944 in that language. `terms.json` lists them for all 24 languages.
5. A translation belongs to one edition. When the English text changes, the translation is updated or marked as outdated.

## Files

Each language folder holds the readme, GP-FCC 01, GP-FCC 02, the transition guide, the national annex template and the site profile checklist. Schemas, test vectors and code are not translated.
