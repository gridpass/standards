> Dies ist eine maschinengestützte Übersetzung von GP-FCC Edition 0.2.1 (Englisch), die noch nicht von einem muttersprachlichen Ingenieur geprüft wurde. Allein der englische Text ist verbindlich. Korrekturen sind willkommen unter https://github.com/gridpass/standards.

# Den Übergang eines Landes zu flexiblen Netzanschlussverträgen gestalten

**Ein Leitfaden für Ministerien, Regulierungsbehörden und Netzbetreiber | Informativ | Edition 0.2.1 | 10. Dezember 2026**

Dieser Leitfaden ist keine Rechtsberatung. Rechtliche und nationale Angaben wurden am 10. Dezember 2026 den angegebenen Quellen entnommen und können sich ändern; prüfen Sie die Quelle, bevor Sie sich auf eine Zeile stützen.

## 1 Die Lücke, die diese Spezifikation schließt

Netzkapazität für neue Fabriken, Rechenzentren, Ladeeinrichtungen und Speicher ist in weiten Teilen Europas knapp. Ein flexibler Netzanschlussvertrag erlaubt einer Anlage den sofortigen Anschluss unter der Bedingung, dass sie ihre Leistung begrenzt, sobald das Netz engpassbehaftet ist.

Das EU-Recht sieht dies bereits vor. Die Richtlinie (EU) 2024/1711 hat Artikel 6a in die Richtlinie (EU) 2019/944 eingefügt. Die Regulierungsbehörde oder eine andere zuständige Behörde „erarbeitet einen Rahmen, der es Übertragungs- und Verteilernetzbetreibern erlaubt, in Gebieten, in denen begrenzte oder keine Netzkapazitäten für neue Anschlüsse verfügbar sind, die Möglichkeit der Vereinbarung flexibler Netzanschlussverträge zu bieten“. Derselbe Artikel endet mit einem technischen Satz:

> „Netznutzer, die einen flexiblen Netzanschluss nutzen, müssen ein Leistungsregelungssystem installieren, das von einer dazu ermächtigten Zertifizierungsstelle zertifiziert ist.“

Die Richtlinie definiert weder „Leistungsregelungssystem“ noch „ermächtigte Zertifizierungsstelle“. In den von uns gelesenen nationalen Texten wiederholen nur der niederländische Gesetzentwurf und die dänische Verordnung über flexible Netzanschlussverträge die Anforderung eines zertifizierten Reglers, und keiner sagt, was der Regler leisten muss, wie schnell, was geschieht, wenn die Verbindung zum Netzbetreiber ausfällt, oder wie die Einhaltung gemessen wird. Jeder Netzbetreiber schreibt daher seine eigene Antwort, jeder Hersteller baut nach mehreren, und ein Zertifikat aus einem Land bedeutet im nächsten nichts.

GP-FCC ist eine fertige Antwort auf diesen Satz: ein Verhaltensvertrag für das Leistungsregelungssystem (GP-FCC 01) und ein Verfahren zu seiner Bewertung (GP-FCC 02). Sie ist offen, frei nutzbar und weder an einen Anbieter noch an ein Protokoll gebunden.

## 2 Wer was entscheidet

| Frage | Entschieden durch | Wo es festgelegt ist |
|---|---|---|
| Dürfen Netzbetreiber flexible Anschlüsse anbieten, wem, und wann werden sie fest? | Gesetzgeber und Regulierungsbehörde | Nationaler Rahmen nach Artikel 6a |
| Wie viel Kapazität ist fest und wie viel flexibel, in welchen Zeitblöcken, zu welchem Netzentgelt? | Netzbetreiber und Kunde, innerhalb des Rahmens | Netzanschlussvertrag |
| Was muss der Regler des Kunden tun, wenn er einen Grenzwert erhält, die Verbindung verliert, neu startet oder ausfällt? | **GP-FCC 01** | Anforderungen FCC-001 bis FCC-025 |
| Wie schnell, wie genau, über welche Schnittstelle, mit welchem Zähler? | Regulierungsbehörde oder Netzbetreiber | Nationaler Anhang (siehe `NATIONAL_ANNEX_TEMPLATE.md`) |
| Wie wird ein Regler bewertet, und welcher Nachweis zeigt, dass ein Grenzwert eingehalten wurde? | **GP-FCC 02** | Stufen L0 bis L3, Verfahren P01 bis P07 |
| Wer darf bewerten und zertifizieren? | Mitgliedstaat | Nationaler Anhang, Einträge NA-41 und NA-42 |
| Was kostet ein Verstoß? | Netzbetreiber und Kunde | Netzanschlussvertrag, außerhalb von GP-FCC |

Die Spezifikation hält sich bewusst aus Kapazitätszuteilung, Tarifen und Märkten heraus. Ein Land kann sie übernehmen, ohne etwas davon zu ändern.

## 3 Der Übergang in sechs Schritten

1. **Den Rahmen setzen.** Artikel 6a umsetzen: wem ein flexibler Anschluss angeboten werden darf, die Kriterien für die Umstellung auf einen festen Anschluss und wann ein flexibler Vertrag dauerhaft sein darf.
2. **Eine Verhaltensspezifikation referenzieren.** Im Rahmen oder in den Anschlussbedingungen der Netzbetreiber die technische Spezifikation benennen, die das Leistungsregelungssystem erfüllen muss. Abschnitt 4 enthält einen Mustertext.
3. **Den nationalen Anhang ausfüllen.** Die national festzulegenden Werte bestimmen: Reaktionszeit, Messgenauigkeit, die Schnittstelle, über die der Grenzwert übertragen wird, die Rückfallregel. Die Vorlage listet jede Entscheidung auf, insgesamt 29. Eine erste Fassung kann eine Kundenklasse auf einer Spannungsebene abdecken.
4. **Die Bewertungsstellen benennen.** Entscheiden, welche Stellen einen Regler bewerten dürfen und ob eine Bewertung aus einem anderen Mitgliedstaat anerkannt wird. Die gegenseitige Anerkennung der Typbewertung (Stufe L2) macht eine gemeinsame Spezifikation erst lohnend.
5. **Pilotieren.** Eine kleine Zahl realer Anschlüsse mit einem oder zwei Netzbetreibern betreiben. Den nationalen Anhang, die Bewertungsergebnisse und die gefundenen Probleme veröffentlichen. Die Probleme als Kommentare zur Spezifikation an die Quelle zurückmelden.
6. **Zum Standard machen.** Den Verweis in die allgemeinen Anschlussbedingungen aufnehmen, einen Stichtag festlegen, ab dem neue flexible Anschlüsse ihm folgen, und den Anhang jährlich überprüfen.

Die Schritte 2 bis 4 erfordern in den meisten Systemen kein neues Gesetz; sie gehören in Netzbetreiberbedingungen, die von der Regulierungsbehörde genehmigt werden.

## 4 Mustertext für den Verweis

Beispielformulierung für den Rahmen einer Regulierungsbehörde oder die Anschlussbedingungen eines Netzbetreibers. An die nationale Rechtsetzungspraxis anpassen.

> **Leistungsregelungssystem.** (1) Ein Netznutzer, der aufgrund eines flexiblen Netzanschlussvertrags angeschlossen ist, hat ein Leistungsregelungssystem zu installieren und zu unterhalten, das GP-FCC, Edition [Edition], Profil [Profil], in der Ergänzung durch den nationalen Anhang [Verweis] entspricht.
>
> (2) Die Konformität ist durch eine Bewertung auf den vom nationalen Anhang geforderten Stufen nachzuweisen, die von einer nach [nationale Vorschrift] anerkannten Stelle durchgeführt wird. Eine in einem anderen Mitgliedstaat nach derselben Edition und demselben Profil ausgestellte Typbewertung ist für die Teile anzuerkennen, die der nationale Anhang nicht ändert.
>
> (3) Der Netzbetreiber hat den Grenzwert, seine Gültigkeitsdauer und die Rückfallkapazität in der von GP-FCC festgelegten Form anzugeben. Die Einhaltung eines Grenzwerts ist anhand der Messung am Anschlusspunkt nach dem Verfahren von GP-FCC 02 zu bestimmen.
>
> (4) Diese Klausel ersetzt nicht die für den Anschluss geltenden Anforderungen an Schutz, Sicherheit und Spannungsqualität.

Ein Verweis muss eine genaue Edition benennen. GP-FCC ist derzeit ein Arbeitsentwurf; ein Pilot darf darauf verweisen, verbindliche allgemeine Bedingungen sollten auf eine stabile Edition warten (Abschnitt 7).

## 5 Wo Europa steht

Der Leitfaden der Kommission zu effizienten und zeitnahen Netzanschlüssen (C/2025/6703, Dezember 2025) zählt 15 Mitgliedstaaten mit irgendeiner Form eines flexiblen Netzanschlussvertrags, in Betrieb oder in Vorbereitung. Die Tabelle zeigt, was die Geräte des Kunden bei Bezugsanschlüssen in den Texten, die wir öffnen konnten, leisten müssen. Die Anforderungen unterscheiden sich in der Art, nicht nur im Wert.

| Land | Instrument | Was die Geräte des Kunden leisten müssen | Quelle |
|---|---|---|---|
| Niederlande | Entscheidungen der Regulierungsbehörde zum Netzkodex über nicht feste Transportrechte; Gesetzentwurf 36 990 | Gesetzentwurf: ein zertifiziertes Leistungsregelungssystem hinter dem Übergabepunkt. Aktuelle Praxis: Transportrecht für mindestens 85 % der Stunden, Einschränkung einen Tag im Voraus angekündigt, keine Gerätespezifikation | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Deutschland | Energiewirtschaftsgesetz, § 17 Absatz 2b, flexible Netzanschlussvereinbarung; § 14a für kleine steuerbare Lasten | Die Vereinbarung enthält technische Anforderungen zur Begrenzung von Entnahme oder Einspeisung, je Netzbetreiber festgelegt | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Österreich | Elektrizitätswirtschaftsgesetz 2025, §§ 103 und 104 | Statischer oder dynamischer Sollwert für die Nettoleistung am Anschlusspunkt, vom Netzbetreiber signalisiert | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Belgien, Flandern | Produkt des Netzbetreibers für Mittelspannungsanschlüsse ab 100 kVA | Fernwirkschrank, Echtzeit-Reduktionssignal, Reaktion innerhalb von 3 Minuten, Unterspannungsrelais, jährliche Prüfung | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Belgien, Wallonien | Im Juni 2026 genehmigte Standardverträge für Mittelspannung | Feste plus flexible Kapazität; der flexible Teil ist inaktiv, bis die Netzbetreiber Echtzeitsteuerung haben | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Dänemark | Verordnung 890/2026 über flexible Netzanschlussverträge; Bedingungen des Netzbetreibers für den Anschluss mit begrenztem Netzzugang | Verordnung: ein zertifiziertes Leistungsregelungssystem, dessen Eigenschaften und Leistungsmerkmale die Methoden der Netzbetreiber festlegen. Bedingungen des Netzbetreibers: der Netzbetreiber kann die Anlage abschalten oder reduzieren; der Verlust des Fernsignals schaltet sie ab; getrennte Messung. Angemeldete Methode des Übertragungsnetzbetreibers für Verbrauch in Verteilernetzen: Reduzierung innerhalb von 12,5 Minuten, Prüfung höchstens einmal pro Kalenderjahr | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Polen | Energierecht in der Fassung von 2026, flexible Netzanschlussvereinbarung | Im Gesetz nicht festgelegt; den Anschlussbedingungen überlassen | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| Frankreich | Optimiertes Anschlussangebot des Übertragungsnetzbetreibers | Ein saisonaler Zeitplan von Stunden, in denen Einspeisung oder Entnahme nicht erlaubt ist; kein Echtzeitsignal | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Finnland | Bedingte Anschlussvereinbarung des Übertragungsnetzbetreibers, in Vorbereitung | Steuersignale des Netzbetreibers, direkte Steuerverbindung, Echtzeitmessungen | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Irland | Anschlusspolitik für Großverbraucher, Dezember 2025 | Netzbetreiber dürfen die Bezugskapazität reduzieren oder in einen nicht festen Status überführen; keine Reglerspezifikation | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Schweden | Studie des Übertragungsnetzbetreibers zu bedingten Vereinbarungen, Juni 2025 | Lastreduktion bei drohender Überlast; keine Signal- oder Gerätespezifikation | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Großbritannien (außerhalb der EU) | Engineering Recommendation G100, Begrenzungssysteme für Bezug und Einspeisung | Überschreitung standardmäßig innerhalb von 1 Minute korrigiert; ausfallsicherer Zustand innerhalb von 15 s nach einem Ausfall; Typprüfung | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

Spanien, Italien, Portugal und Ungarn haben ebenfalls Instrumente oder bereiten sie vor; wir haben ihre Primärtexte für Bezugsanschlüsse noch nicht gelesen und lassen sie weg. Korrekturen und Ergänzungen sind als Issues willkommen.

## 6 Verhältnis zu bestehenden Normen

GP-FCC ersetzt keinen Netzkodex, keine Schutznorm und kein Kommunikationsprotokoll. Sie legt das Verhalten dazwischen fest.

- **Kommunikationsprotokolle** (IEC 60870-5-104, IEC 61850, OpenADR 3, nationale Echtzeitschnittstellen) übertragen den Grenzwert. Der nationale Anhang benennt das Protokoll und ordnet es der GP-FCC-Freigabe zu (Eintrag NA-30).
- **prEN 50763** (CENELEC, 2026 in der Umfrage) behandelt die Bewertung von Flexibilitätsdiensten aus Netzsicht. Sie betrifft Dienste, nicht den Regler eines flexiblen Anschlusses. Ein Abschnitt-für-Abschnitt-Vergleich ist offene Arbeit.
- **CLC/prTS 50783-1** (Anforderungen an disponible Lasten, neues Projekt) ist das nächstliegende europäische Arbeitsvorhaben zur lastseitigen Regelung. Sein Text ist noch nicht öffentlich.
- **ENA EREC G100** ist die vollständigste bestehende nationale Regel für die Bezugsbegrenzung. GP-FCC übernimmt deren Trennung von Betriebszuständen, Typverifikation und Installationsverifikation.

Wir haben kein europäisches oder internationales Arbeitsvorhaben zum Leistungsregelungssystem nach Artikel 6a oder zu seiner Zertifizierung gefunden. Falls es eines gibt, teilen Sie es uns mit.

## 7 Vom Entwurf zur Norm

Eine Regierung sollte nicht vom Dokument eines einzelnen Unternehmens abhängig sein. Der geplante Weg:

1. **Öffentliche Prüfung** dieses Entwurfs, offen bis 8. Januar 2027, wobei jeder Kommentar und seine Behandlung veröffentlicht werden.
2. **Pilotprojekte und unabhängige Umsetzungen.** Eine spätere Edition wird erst dann als stabil bezeichnet, wenn mindestens zwei unabhängig gebaute Umsetzungen und eine bewertete Installation vorliegen.
3. **Ein CENELEC Workshop Agreement.** Ein Workshop steht jedem Interessierten offen, wird von einem nationalen Komitee geleitet und liefert ein Dokument mit 3 Jahren Gültigkeit, das später eine Technische Spezifikation oder eine Europäische Norm werden kann. Ein nationales Komitee muss ihn ausrichten; Netzbetreiber und Regulierungsbehörden, die diesen Weg wünschen, können dies in einem Issue sagen.
4. **Übergabe.** Sobald eine anerkannte Stelle die Arbeit übernimmt, hat deren Text Vorrang, und dieses Repository wird zu ihrer Testreihe.

## 8 Was dieser Entwurf noch nicht leistet

- Das erste Profil, S1, umfasst einen Anschlusspunkt, den Bezug von Wirkleistung, jeweils eine zeitlich begrenzte Freigabe und einen festen Rückfall. Zeitblockfahrpläne für ein ganzes Jahr, Einspeisegrenzen und mehrere Zuleitungen erfordern ein späteres Profil.
- Weder Hardware noch eine Anlage wurde danach bewertet. Die 36 Referenztests sind offline und synthetisch.
- Keine Bewertungsstelle hat sich bereit erklärt, danach zu zertifizieren.
- Die Übersetzungen sind maschinengestützt und noch nicht von muttersprachlichen Ingenieuren geprüft. Der englische Text hat Vorrang.
