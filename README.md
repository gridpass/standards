# GP-FCC: Flexible Connection Control

**An open specification that lets a country move from firm-only grid connections to flexible connection agreements.**

Edition 0.2.1 · Public working draft, request for comments · 10 December 2026

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Why it exists

Factories, data centres, chargers and storage wait years for grid capacity. A flexible connection agreement lets a site connect now if it limits its power when the network is constrained. EU law asks every Member State for a framework for such agreements, and requires the connected site to install "a power control system that is certified by an authorised certifier" (Directive (EU) 2019/944, Article 6a).

No law says what that control system must do. GP-FCC does. It gives regulators and system operators one text to reference, manufacturers one behaviour to build, and assessors one method to test.

## What is in the package

| Document | For whom | Content |
|---|---|---|
| [Transition guide](ADOPTION.md) | Ministries, regulators, system operators | The steps from firm-only connections to flexible agreements, model reference text, and where 12 European systems stand |
| [National annex template](NATIONAL_ANNEX_TEMPLATE.md) | Regulators, system operators | The 29 decisions a country or operator makes: values, interface, assessors |
| [GP-FCC 01](GP-FCC-01.md) | Manufacturers, site engineers | Functional specification: 25 requirements on limits, fallback, faults, restart and evidence |
| [GP-FCC 02](GP-FCC-02.md) | Assessment bodies, laboratories | Assessment levels L0 to L3, the measurement decision rule and 7 reference procedures |
| [Site profile checklist](SITE_PROFILE_CHECKLIST.md) | Operators, site owners | What must be known and approved before a site is enabled |
| [Schemas](https://github.com/gridpass/standards/tree/main/schemas), [tests](https://github.com/gridpass/standards/tree/main/tests), [profiles](https://github.com/gridpass/standards/tree/main/profiles) | Implementers | 3 JSON Schemas, an offline reference model and 36 test scenarios |

## How it works, in five rules

1. The site has a fallback cap it may always import, and a maximum it may import only with permission.
2. Permission is an allowance from the operator: a cap, a start and an end. A new allowance replaces the old one.
3. Without a valid allowance, or when the link, the clock, the meter or the actuators are not healthy, the limit is the fallback cap.
4. After a fault nothing comes back by itself. A fresh allowance and an authorised rearm are needed.
5. Compliance is judged from an independent meter at the connection point, and measurement uncertainty counts against the site.

A country sets the numbers (how fast, how accurate, which interface) in its national annex. The rules stay the same everywhere, so a controller assessed in one country can be accepted in another.

## Status

This is a working draft published for review. It is not a European standard, a certificate, a grid code or a permission to operate.

- Comment period: 9 December 2026 to 8 January 2027. Comment through [GitHub issues](https://github.com/gridpass/standards/issues).
- The 36 reference scenarios pass. They are offline and synthetic.
- No hardware or installed site has been assessed. No independent implementation exists yet.
- Edition 0.2.1 adds the transition guide, the national annex template, governance documents and translations. The normative text, schemas and tests are unchanged from 0.2.
- The first profile, S1, covers one connection point, active-power import, one allowance at a time and a fixed fallback.

## Use it

Read the [transition guide](ADOPTION.md) first if you write rules, and [GP-FCC 01](GP-FCC-01.md) first if you build equipment.

Run the reference checks with Python 3.10 or later:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

The reference model is a test oracle. It must not be used to control equipment.

## Take part

Anyone may comment, propose changes and take part in decisions on equal terms. See [governance](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) and [contributing](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Every comment gets a published answer in the [disposition log](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Translations are machine-assisted and not yet reviewed by native-speaking engineers. The English text prevails. See the [translation policy](https://github.com/gridpass/standards/blob/main/translations/README.md) to correct or review one.

## Licence

Specification text, schemas and examples: CC BY 4.0. Reference test code: Apache-2.0. See [licensing](https://github.com/gridpass/standards/blob/main/LICENSE.md).
