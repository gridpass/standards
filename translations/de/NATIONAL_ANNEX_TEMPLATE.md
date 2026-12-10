> Dies ist eine maschinengestützte Übersetzung von GP-FCC Edition 0.2.1 (Englisch), die noch nicht von einem muttersprachlichen Ingenieur geprüft wurde. Allein der englische Text ist verbindlich. Korrekturen sind willkommen unter https://github.com/gridpass/standards.

# Vorlage für den nationalen Anhang zu GP-FCC

**Informativ | Edition 0.2.1 | 10. Dezember 2026**

GP-FCC 01 legt das Verhalten eines Reglers für flexible Netzanschlüsse fest und überlässt die Zahlen einem Profil (GP-FCC 01, 4.2: „Es gibt keine allgemeingültigen Grenzwerte für Reaktionszeit oder Überschreitung bei S1“). In einem nationalen Anhang legt eine Regulierungsbehörde, ein Netzbetreiber oder ein nationales Normungskomitee diese Zahlen fest und benennt die anzuwendenden nationalen Regeln. Ein Anhang je Land oder je Netzbetreiber, wo die nationalen Regeln die Wahl den Netzbetreibern überlassen.

Diese Datei nach `national/<country code>/ANNEX.md` kopieren, jede Zeile ausfüllen und als Pull Request einreichen oder selbst veröffentlichen. Eine leere Zeile bedeutet „nicht entschieden“; ein Standortprofil kann sich nicht auf einen nicht entschiedenen Parameter stützen.

## A. Identität

| Punkt | Eintrag |
|---|---|
| Land und gegebenenfalls Netzbetreiber oder Region | |
| Herausgebende Stelle und ihre Befugnis, diesen Anhang herauszugeben | |
| Referenzierte GP-FCC-Edition und referenziertes Profil (zum Beispiel 0.2, S1) | |
| Version, Datum und Status des Anhangs (Entwurf, Konsultation, in Kraft) | |
| Kontakt für Stellungnahmen | |
| Sprache des verbindlichen Textes | |

## B. Rechtsgrundlage und Anwendungsbereich

| ID | Entscheidung | Eintrag |
|---|---|---|
| NA-01 | Nationales Instrument, das flexible Netzanschlussverträge erlaubt (Gesetz, Netzkodex, Tarifentscheidung, Netzbetreiberregel), mit Verweis | |
| NA-02 | Kundenklassen, Spannungsebenen und Anschlusskapazitäten, für die der Anhang gilt | |
| NA-03 | Wer ist der „Netzbetreiber“ und die „Autorität“ nach GP-FCC 01 FCC-004 (Verteilernetzbetreiber, Übertragungsnetzbetreiber, eine beauftragte Plattform) | |
| NA-04 | Nationale Regeln, die Vorrang vor GP-FCC haben (GP-FCC 01, 2.3), aufgeführt mit Verweis | |
| NA-05 | Funktionen außerhalb von S1, die die nationalen Regeln zusätzlich verlangen (Einspeisebegrenzung, Blindleistung, Phasenstrom; GP-FCC 01, 1.3), und die Dokumente, die sie regeln | |

## C. National festgelegte Parameter

Jeder Parameter ist ein Feld des Standortprofils (`schemas/profile.schema.json`). Ein fester Wert, ein zulässiger Bereich oder die Regel angeben, nach der der Netzbetreiber ihn für eine Anlage festlegt. Die Quelle der Regel nennen.

| ID | Profilfeld | Bedeutung | Nationaler Wert, Bereich oder Regel |
|---|---|---|---|
| NA-10 | `fallback_w` | Wie die Rückfallobergrenze F abgeleitet wird (zum Beispiel die feste Kapazität im Netzanschlussvertrag) | |
| NA-11 | `max_import_w` | Wie die Maximalobergrenze M abgeleitet wird | |
| NA-12 | `max_allowance_ms` | Längste Gültigkeit einer Freigabe | |
| NA-13 | `detection_budget_ms` | Längste Zeit zur Erkennung des Verlusts einer Bereitschaftsbedingung | |
| NA-14 | `response_budget_ms` | Längste Zeit vom Ereignis bis zu einem Bezug auf oder unter dem verringerten Grenzwert, einschließlich Erkennung | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Ob der Bezug während des Reaktionsbudgets über dem verringerten Grenzwert bleiben darf, und die dann geltende Obergrenze | |
| NA-16 | `measurement_interval_ms` | Mittelungsintervall der Referenzmessung | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Zulässige Messunsicherheit und die minimale Regelmarge | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Auswertungsperiode und maximale Alter von Messung und Gesundheit der Verbindung zum Netzbetreiber | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Zeitqualität | |
| NA-20 | `max_recovery_ramp_w_per_s` | Schnellster zulässiger Anstieg des Bezugs nach Ende einer Einschränkung | |

## D. Schnittstelle, Messung und Schutz

| ID | Entscheidung | Eintrag |
|---|---|---|
| NA-30 | Fernwirkschnittstelle, die die Freigabe überträgt (Protokoll, Edition, Netzbetreiberprofil), und ihre Zuordnung zum kanonischen Befehl (`schemas/command.schema.json`) | |
| NA-31 | Wie die Herkunft eines Befehls validiert wird und welche Sicherheitsanforderungen gelten (FCC-004) | |
| NA-32 | Akzeptierte Zeitquellen und die Regel bei Uhrenverlust (FCC-007) | |
| NA-33 | Referenzmessgerät: erforderliche Genauigkeitsklasse, Eigentum, und ob der Abrechnungszähler dienen darf (FCC-016) | |
| NA-34 | Wann eine unabhängige Schutzfunktion erforderlich ist und welche abschließenden Handlungen zulässig sind (FCC-011, FCC-017) | |
| NA-35 | Wiederscharfschaltung: wer sie autorisieren darf und auf welchem Weg (FCC-009, FCC-012) | |

## E. Bewertung und Lebenszyklus

| ID | Entscheidung | Eintrag |
|---|---|---|
| NA-40 | Vor dem Betrieb erforderliche Bewertungsstufen nach GP-FCC 02 (L0 bis L3), je Kundenklasse | |
| NA-41 | Zur Bewertung anerkannte Stellen und die Grundlage dieser Anerkennung | |
| NA-42 | Ob eine Typbewertung (L2) durch eine anerkannte Stelle in einem anderen Land anerkannt wird | |
| NA-43 | Intervall der wiederkehrenden Verifikation und was eine erneute Bewertung auslöst (FCC-024) | |
| NA-44 | Aufbewahrungsdauer der Nachweise, wer auf Aufzeichnungen zugreifen darf, und die datenschutzrechtliche Grundlage (FCC-019, FCC-021) | |
| NA-45 | Meldung von Störungen und von nicht konformen Intervallen: an wen, wie schnell (FCC-025) | |
| NA-46 | Folge eines nicht konformen Intervalls nach dem Netzanschlussvertrag (nur Verweis; kommerzielle Bedingungen bleiben außerhalb von GP-FCC) | |

## F. Was ein Anhang nicht ändern kann

Ein Anhang legt Werte fest und benennt Behörden. Er ändert nicht das Verhalten, das zwei Umsetzungen austauschbar macht. Das Folgende gilt in jedem Land (GP-FCC 01, 2.3):

1. Ein ungültiger, verspäteter, wiedereingespielter oder nicht authentifizierter Befehl lockert nie einen Grenzwert (FCC-005).
2. Eine neue angenommene Freigabe ersetzt die vorherige vollständig (FCC-006).
3. Ohne gültige, aktive Freigabe und volle Bereitschaft ist der Grenzwert die Rückfallobergrenze F (FCC-007, FCC-010).
4. Der Verlust einer Bereitschaftsbedingung schaltet den Regler unscharf und verwirft die Freigabe (FCC-011).
5. Nichts wird automatisch wiederhergestellt: Ein neuer Befehl und eine autorisierte Wiederscharfschaltung sind erforderlich (FCC-012).
6. Die Einhaltung wird anhand einer unabhängigen Messung am Anschlusspunkt beurteilt, wobei die Unsicherheit zulasten der Anlage geht (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. Prüfurteil, elektrischer Status und Nachweisqualität werden getrennt aufgezeichnet (FCC-022).

Ein nationaler Bedarf, der einer dieser Regeln widerspricht, ist ein Kommentar zur Spezifikation und kein Eintrag im Anhang. Er ist als Issue einzubringen, damit die nächste Edition ihn für alle klären kann.

## G. Abweichungen und offene Punkte

| Abschnitt oder Feld | Nationale Abweichung oder offene Frage | Begründung | Upstream eingebracht (Issue-Link) |
|---|---|---|---|
| | | | |
