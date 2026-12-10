# Contributing

## Comment on the specification

Open an issue with the "Technical comment" template. Name the edition and the clause or requirement ID, describe the problem, and propose wording and a test where you can. State your organisation and role if you are able to; it helps keep the review balanced. Every comment is answered in `DISPOSITIONS.md`.

Do not post confidential connection data, customer data or security vulnerabilities in public issues. For vulnerabilities see `SECURITY.md`.

## Propose a change

1. Open an issue first for anything that changes a requirement, a schema or a test.
2. Send a pull request that references the issue. Keep requirement IDs stable; a withdrawn ID is never reused.
3. A change to behaviour comes with a change to `tests/vectors.json` and `traceability.csv`.
4. Run the checks:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
python tools/check_translations.py
```

## Correct or review a translation

Edit the file under `translations/<code>/` and send a pull request. Keep requirement IDs, numbers, field names and the tokens in capitals (PASS, FALLBACK and so on) exactly as in English. Use the terms of EU law listed in `translations/terms.json`. Native-speaking engineers who review a full translation are named in `translations/README.md`.

## Add a national annex

Copy `NATIONAL_ANNEX_TEMPLATE.md` to `national/<country code>/ANNEX.md`, fill it in and send a pull request. `national/EXAMPLE/` holds a completed annex for a fictional country and a site profile that satisfies it. The issuing body remains the owner of its annex.

## Sign-off

Each commit carries a `Signed-off-by` line (`git commit -s`), by which you certify the [Developer Certificate of Origin 1.1](https://developercertificate.org/). Contributions are licensed as set out in `LICENSE.md`.

## Conduct

Participation follows the [Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/). Report a problem to the editor through a private message to the GridPass organisation owners on GitHub.
