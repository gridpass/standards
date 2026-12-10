> Dies ist eine maschinengestützte Übersetzung von GP-FCC Edition 0.2.1 (Englisch), die noch nicht von einem muttersprachlichen Ingenieur geprüft wurde. Allein der englische Text ist verbindlich. Korrekturen sind willkommen unter https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (Flexible Netzanschlusssteuerung)

**Eine offene Spezifikation, mit der ein Land von ausschließlich festen Netzanschlüssen zu flexiblen Netzanschlussverträgen übergehen kann.**

Edition 0.2.1 · Öffentlicher Arbeitsentwurf, Aufforderung zur Stellungnahme · 10. Dezember 2026

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Warum es sie gibt

Fabriken, Rechenzentren, Ladeeinrichtungen und Speicher warten Jahre auf Netzkapazität. Ein flexibler Netzanschlussvertrag erlaubt einer Anlage den sofortigen Anschluss, wenn sie ihre Leistung begrenzt, sobald das Netz engpassbehaftet ist. Das EU-Recht verlangt von jedem Mitgliedstaat einen Rahmen für solche Verträge und schreibt vor, dass die angeschlossene Anlage „ein Leistungsregelungssystem, das von einer dazu ermächtigten Zertifizierungsstelle zertifiziert ist“, installieren muss (Richtlinie (EU) 2019/944, Artikel 6a).

Kein Gesetz legt fest, was dieses Regelungssystem leisten muss. GP-FCC tut es. Die Spezifikation gibt Regulierungsbehörden und Netzbetreibern einen einheitlichen Text zum Verweisen, Herstellern ein einheitliches Verhalten zum Bauen und Prüfstellen eine einheitliche Methode zum Prüfen.

## Was das Paket enthält

| Dokument | Für wen | Inhalt |
|---|---|---|
| [Leitfaden für den Übergang](ADOPTION.md) | Ministerien, Regulierungsbehörden, Netzbetreiber | Die Schritte von ausschließlich festen Anschlüssen zu flexiblen Verträgen, ein Mustertext für Verweise und der Stand in 12 europäischen Systemen |
| [Vorlage für den nationalen Anhang](NATIONAL_ANNEX_TEMPLATE.md) | Regulierungsbehörden, Netzbetreiber | Die 29 Entscheidungen, die ein Land oder ein Netzbetreiber trifft: Werte, Schnittstelle, Bewertungsstellen |
| [GP-FCC 01](GP-FCC-01.md) | Hersteller, Anlagenplaner | Funktionale Spezifikation: 25 Anforderungen zu Grenzwerten, Rückfall, Störungen, Wiederanlauf und Nachweisen |
| [GP-FCC 02](GP-FCC-02.md) | Bewertungsstellen, Laboratorien | Bewertungsstufen L0 bis L3, die Entscheidungsregel für Messungen und 7 Referenzverfahren |
| [Checkliste für das Standortprofil](SITE_PROFILE_CHECKLIST.md) | Netzbetreiber, Anlagenbetreiber | Was bekannt und genehmigt sein muss, bevor eine Anlage freigeschaltet wird |
| [Schemas](https://github.com/gridpass/standards/tree/main/schemas), [tests](https://github.com/gridpass/standards/tree/main/tests), [profiles](https://github.com/gridpass/standards/tree/main/profiles) | Umsetzer | 3 JSON-Schemas, ein Offline-Referenzmodell und 36 Testszenarien |

## Wie es funktioniert, in fünf Regeln

1. Die Anlage hat eine Rückfall-Obergrenze, die sie jederzeit beziehen darf, und ein Maximum, das sie nur mit Erlaubnis beziehen darf.
2. Die Erlaubnis ist eine Freigabe des Netzbetreibers: eine Obergrenze, ein Beginn und ein Ende. Eine neue Freigabe ersetzt die alte.
3. Ohne gültige Freigabe oder wenn die Verbindung, die Uhr, der Zähler oder die Stellglieder nicht in Ordnung sind, gilt als Grenzwert die Rückfall-Obergrenze.
4. Nach einer Störung kommt nichts von selbst zurück. Erforderlich sind eine neue Freigabe und eine autorisierte Wiederscharfschaltung.
5. Die Einhaltung wird anhand eines unabhängigen Zählers am Anschlusspunkt beurteilt, und die Messunsicherheit geht zulasten der Anlage.

Ein Land legt die Zahlen (wie schnell, wie genau, welche Schnittstelle) in seinem nationalen Anhang fest. Die Regeln bleiben überall gleich, sodass ein in einem Land bewerteter Regler in einem anderen Land anerkannt werden kann.

## Status

Dies ist ein zur Prüfung veröffentlichter Arbeitsentwurf. Er ist keine Europäische Norm, kein Zertifikat, kein Netzkodex und keine Betriebserlaubnis.

- Kommentierungsfrist: 9. Dezember 2026 bis 8. Januar 2027. Stellungnahmen über [GitHub issues](https://github.com/gridpass/standards/issues).
- Die 36 Referenzszenarien werden bestanden. Sie sind offline und synthetisch.
- Es wurde weder Hardware noch eine installierte Anlage bewertet. Eine unabhängige Umsetzung gibt es noch nicht.
- Edition 0.2.1 ergänzt den Leitfaden für den Übergang, die Vorlage für den nationalen Anhang, Dokumente zur Steuerung des Vorhabens und Übersetzungen. Normativer Text, Schemas und Tests sind gegenüber 0.2 unverändert.
- Das erste Profil, S1, umfasst einen Anschlusspunkt, den Bezug von Wirkleistung, jeweils eine Freigabe und einen festen Rückfall.

## Anwendung

Lesen Sie zuerst den [Leitfaden für den Übergang](ADOPTION.md), wenn Sie Regeln verfassen, und zuerst [GP-FCC 01](GP-FCC-01.md), wenn Sie Geräte bauen.

Führen Sie die Referenzprüfungen mit Python 3.10 oder neuer aus:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

Das Referenzmodell ist ein Testorakel. Es darf nicht zur Steuerung von Geräten verwendet werden.

## Mitarbeit

Jeder darf kommentieren, Änderungen vorschlagen und gleichberechtigt an Entscheidungen mitwirken. Siehe [governance](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) und [contributing](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Jeder Kommentar erhält eine veröffentlichte Antwort im [disposition log](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Übersetzungen sind maschinengestützt und noch nicht von muttersprachlichen Ingenieuren geprüft. Der englische Text hat Vorrang. Siehe die [translation policy](https://github.com/gridpass/standards/blob/main/translations/README.md), um eine Übersetzung zu korrigieren oder zu prüfen.

## Lizenz

Text der Spezifikation, Schemas und Beispiele: CC BY 4.0. Referenz-Testcode: Apache-2.0. Siehe [licensing](https://github.com/gridpass/standards/blob/main/LICENSE.md).
