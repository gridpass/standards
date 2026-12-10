> Dies ist eine maschinengestützte Übersetzung von GP-FCC Edition 0.2.1 (Englisch), die noch nicht von einem muttersprachlichen Ingenieur geprüft wurde. Allein der englische Text ist verbindlich. Korrekturen sind willkommen unter https://github.com/gridpass/standards.

# GP-FCC 01 — Flexible Connection Control

**Funktionale Spezifikation und Konformitätsspezifikation | Öffentlicher Arbeitsentwurf 0.2 | 9. Dezember 2026**

Status: vorgeschlagene technische Spezifikation von GridPass. Keine EN, kein nationaler Netzkodex, kein anerkanntes Zertifizierungssystem, keine Anlagengenehmigung und keine Konformitätserklärung. Durch dieses Dokument wird kein Gerät zertifiziert. Veröffentlicht zur öffentlichen fachlichen Prüfung. Die externe Prüfung ist noch offen. Der normative Text steht in den Abschnitten 1–11 und in den in Abschnitt 2 aufgeführten Schemas; Hintergrund und Beispiele sind informativ, sofern nicht ausdrücklich etwas anderes bestimmt ist.

## 1 Anwendungsbereich

1.1 Diese Spezifikation legt das beobachtbare Verhalten eines kundenseitigen Leistungsregelungssystems (PCS) fest, das flexible Grenzwerte für den Bezug von Wirkleistung an einem erklärten Anschlusspunkt (PoC) durchsetzt. Sie legt einen gemeinsamen Regelungsvertrag, ein Datenmodell für das Standortprofil und ein Verfahren für Konformitätsnachweise fest. Ein PCS darf unterschiedliche lokale Regler, Laststeuerungen oder Speicher verwenden, sofern das bewertete System das geforderte Verhalten erbringt.

1.2 Das erste Profil, **S1**, unterstützt eine feste Rückfall-Bezugsobergrenze und eine einzelne, zeitlich begrenzte, vom Netzbetreiber autorisierte Bezugsfreigabe. Durch dieses Profil wird nur der positive Netto-Wirkleistungsbezug gesteuert. Eine neu angenommene Freigabe ersetzt die vorhergehende Freigabe atomar. Komplexere Fahrpläne können durch ein künftiges Profil umgesetzt werden; diese Version erhebt keinen Anspruch auf Interoperabilität mit einem bestimmten Übertragungsprotokoll.

1.3 S1 DARF NICHT als alleinige Regelungsfunktion verwendet werden, wenn ein Anschluss eine Einspeisebegrenzung, eine Begrenzung von Phasenstrom oder Scheinleistung, eine Spannungs- oder Blindleistungsregelung, mehrere unabhängig begrenzte Zuleitungen oder Notfall-Grenzwerte unterhalb des erklärten Rückfalls erfordert. Solche Anforderungen MÜSSEN durch gesondert akzeptierte Funktionen abgedeckt werden, und deren Zusammenwirken MUSS bei der Installation bewertet werden. Unabhängige elektrische Schutzeinrichtungen und Personenschutzeinrichtungen liegen außerhalb des Protokolls und bleiben wirksam. Dieses Dokument weist keine Kapazität zu, legt keine Marktabrechnung fest und genehmigt keinen Betrieb im Netz.

## 2 Normative Dokumente und Sprache

2.1 Die folgenden Dateien gehören zu dieser Edition: GP-FCC-01.md (funktionales Verhalten); GP-FCC-02.md (Prüf- und Bewertungsverfahren); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. Das Referenzprofil, die Testvektoren und das Offline-Orakel sind erläuternde Umsetzungshilfen und keine normative Reglerimplementierung. Widersprechen die Hilfen den normativen Abschnitten oder Schemas, ist die Abweichung zu melden; bis zur Klärung darf sich keine Konformitätsaussage auf den widersprüchlichen Teil stützen. Widersprechen sich Text und ein normatives Schema, ist die betroffene Aussage bis zu einer redaktionellen Korrektur blockiert.

2.2 MUSS (SHALL) bedeutet zwingend; DARF NICHT (SHALL NOT) bedeutet verboten; SOLLTE (SHOULD) bedeutet empfohlen, wobei eine Abweichung mit Begründung zu dokumentieren ist; DARF (MAY) bedeutet zulässig. Diese Wörter haben nur in Großbuchstaben normative Wirkung. Nummerierte Anforderungs-IDs bezeichnen prüfbare Aussagen. Konformität wird gegenüber genau dieser Edition und einem benannten Profil behauptet, nicht gegenüber einem unversionierten Dokument oder einer Marke.

2.3 Die externen Verweise in der informativen Literaturliste dienen als Orientierung für die Einführung. Geltendes Recht, Anschlussdokumente des Netzbetreibers und die darin enthaltenen verbindlichen Sicherheitsanforderungen haben Vorrang. Eine Unvereinbarkeit MUSS eine Konformitätsaussage für eine S1-Installation blockieren, bis sie behoben ist; ein Netzbetreiberprofil kann sich nicht stillschweigend über eine Invariante hinwegsetzen.

## 3 Begriffe und Größen

| Begriff | Definition |
|---|---|
| PoC | Die im Standortprofil bezeichnete einzelne elektrische Grenze, einschließlich des Zählers und aller Leiter innerhalb ihrer bewerteten Messabdeckung. |
| Bezugsleistung P | Vorzeichenbehaftete Wirkleistung am PoC, positiv in die Kundenanlage hinein; negativ bedeutet Einspeisung. Einheit: ganzzahlig in W bei Befehlen. |
| F | Vereinbarte Rückfall-Bezugsobergrenze in W. Diese Obergrenze ist weder eine Versorgungszusage noch eine Erlaubnis, andere elektrische Betriebsmittel zu betreiben. |
| M | Maximale vertraglich vereinbarte Bezugsobergrenze in W innerhalb von S1; F ≤ M. |
| Freigabe | Eine validierte, vom Netzbetreiber ausgehende Obergrenze und ein halboffenes UTC-Gültigkeitsintervall [from, until). |
| Wirksamer Grenzwert L | Logischer Bezugsgrenzwert, berechnet aus der angenommenen Freigabe, der Bereitschaft und der Betriebsart. |
| Regelziel | Internes Regelungsziel für die Aktoren. Es kann restriktiver als L sein, um Unsicherheit und Dynamik zu berücksichtigen. |
| Übergangsfenster | Ein ausdrücklich akzeptierter, begrenzter Zeitraum zum Erreichen einer verringerten Obergrenze, der niemals eine Überschreitung des gesondert geltenden absoluten Grenzwerts erlaubt. |
| Schutzanforderung | Anforderung an die gesondert bewertete Schutzfunktion. Sie ist kein Nachweis dafür, dass eine elektrische Trennung oder ein begrenzter Bezugszustand eingetreten ist. |
| Bereitschaft | Verifizierte Konfiguration, Messungen, Aktorfähigkeit, Rückfallfähigkeit, Regelungshoheit, Verfügbarkeit der Überwachungseinrichtung und erforderliche Eingaben der Autorität. |
| Prüfurteil | PASS, FAIL, BLOCKED oder UNVERIFIED für eine benannte Aussage unter angegebenen Prüfbedingungen. |
| Elektrischer Status | COMPLIANT, NON_COMPLIANT oder UNVERIFIED gegenüber einer unabhängig festgelegten elektrischen Hüllkurve. Nicht gleichbedeutend mit dem Prüfurteil. |

## 4 Systemgrenze und Standortprofil

**FCC-001 — Boundary.** Der Lieferant MUSS das PCS, das Gateway, den gemessenen PoC, die Endstellglieder, die Schutzschnittstellen, die Firmware, die Konfiguration und die externen Abhängigkeiten benennen. Das Standortprofil MUSS den Anschlussnehmer, den Netzbetreiber und das verbindliche Anschlussdokument benennen. Der Lieferant MUSS die nach 1.3 erforderlichen, gesondert bewerteten Funktionen erklären.

**FCC-002 — Profile validation.** Ein Profil MUSS dem Profilschema und den semantischen Regeln in 4.1 entsprechen. Erforderliche Felder DÜRFEN NICHT aus fehlenden Daten abgeleitet werden. Ein Laborprofil MUSS als LAB bezeichnet werden; es DARF NICHT zur Genehmigung eines installierten Anschlusses verwendet werden. Ein Betriebsprofil MUSS als SITE bezeichnet werden und identifizierte Genehmigungsnachweise enthalten. Eine Zeichenkette mit einem Genehmigungsverweis allein belegt keine Genehmigung.

**FCC-003 — Units and boundary.** Das PCS MUSS Obergrenzen als nichtnegative ganzzahlige W am benannten PoC mit positivem Bezugsvorzeichen auslegen. Ein Gateway MUSS andere Einheiten exakt umrechnen oder einen nicht darstellbaren oder mehrdeutigen Wert zurückweisen. MVA, Strom und Wirkleistung DÜRFEN NICHT als austauschbar behandelt werden. Alle Zeitfelder in Befehlen MÜSSEN ganzzahlige UTC-Unix-Millisekunden sein; das Intervall schließt seinen Beginn ein und sein Ende aus. Dauerzeitgeber MÜSSEN eine monotone Zeitbasis verwenden.

4.1 Die folgenden semantischen Prüfungen ergänzen das JSON-Schema. `fallback_w` MUSS ≤ `max_import_w` sein. `margin_w` MUSS ≤ `fallback_w` sein. Die erklärte maximale Unsicherheit MUSS ≤ `margin_w` sein. Das Messintervall MUSS ≤ den Erkennungs- und Reaktionsbudgets sein. Die Auswertungsperiode und die maximalen Alter von Messung und Netzbetreiber-Gesundheitsmeldung MÜSSEN ≤ dem Erkennungsbudget sein. Der maximale Uhrenfehler und der Zeitabgleichsfehler MÜSSEN kleiner als das Messintervall sein; die Bewertungsstelle MUSS sie bei der Auswertung von Proben an Intervallgrenzen berücksichtigen. Das Erkennungsbudget MUSS ≤ dem gesamten Reaktionsbudget sein. Die absolute Obergrenze des Übergangs MUSS ≤ `max_import_w` und ≥ `fallback_w` sein. Die Kennung und die Epoche der Autorität MÜSSEN mit dem in Betrieb genommenen Profil übereinstimmen. Ein SITE-Profil MUSS Dokumentverweise für den zulässigen Übergang, das Messverfahren, die Machbarkeit des Rückfalls, die Schutzkoordination und den Umfang der unabhängigen Bewertung angeben. Ist eine dieser Bedingungen ungeklärt, MUSS der flexible Betrieb gesperrt bleiben.

4.2 Profile legen Werte für einen bestimmten Test oder Standort fest. Es gibt keine allgemeingültigen Grenzwerte für Reaktionszeit oder Überschreitung bei S1. Die mitgelieferten Werte LAB-S1-01 sind synthetisch und DÜRFEN NICHT als Netzkodex-Anforderungen behandelt werden.

## 5 Vertrag über die Freigabe des Netzbetreibers

**FCC-004 — Authority.** Ein PCS MUSS eine Freigabe nur über die Autorität und die Anschlusszuordnung annehmen, die in seinem Profil in Betrieb genommen wurden. Der Transportadapter MUSS ein unabhängig begründetes Ergebnis der Herkunftsprüfung liefern. JSON-Felder sind Kennungen, keine Authentifizierung. Der Lieferant MUSS für die tatsächliche Schnittstelle den Aufbau des Vertrauens, den Sicherheitslebenszyklus, die Uhrenqualität und die Erkennung von Verbindungsverlust dokumentieren.

**FCC-005 — Valid command.** Der kanonische Befehl MUSS command.schema.json erfüllen; mit der Anschlusszuordnung, der Autorität und der Epoche des Profils übereinstimmen; eine Sequenznummer haben, die größer ist als der gespeicherte Höchststand der angenommenen Sequenznummern; from < until haben; until > aktuelle UTC haben; eine Dauer ≤ `max_allowance_ms` haben; und F ≤ Obergrenze ≤ M haben. Ein PCS MUSS einen Befehl zurückweisen, der eine dieser Prüfungen nicht besteht, und den Grund aufzeichnen. Kein ungültiger Befehl DARF einen bestehenden Grenzwert lockern. Eine Änderung des Profils oder der Epoche der Autorität MUSS in einem gesondert autorisierten Inbetriebnahmeverfahren erfolgen, während der flexible Betrieb gesperrt ist; ein Befehl kann kein Zurücksetzen der Epoche verlangen.

**FCC-006 — Atomic replacement.** Die Annahme MUSS den Höchststand der Sequenznummer dauerhaft festschreiben, bevor der Befehl flexibel genutzt wird. Die Annahme MUSS die gesamte vorherige Freigabe ersetzen; es gibt kein Zusammenführen, keine Warteschlange und keine stillschweigende Fortsetzung. Ein Befehl, der in der Zukunft beginnt, entzieht die bisherige flexible Erlaubnis sofort; die Anlage verwendet F, bis das neue Intervall beginnt. Aussteller MÜSSEN diese Ersetzungsregel berücksichtigen. Eine Zurückweisung MUSS die zuvor angenommene Freigabe unverändert lassen, vorbehaltlich ihres eigenen Ablaufs und ihrer eigenen Störungsregeln.

**FCC-007 — Time validity.** Zum genauen Beginn eines gültigen Intervalls wird die Freigabe wirksam; zu seinem genauen Ende hört sie auf, wirksam zu sein. Eine fehlende, ungültige, abgelaufene oder noch nicht aktive Erlaubnis DARF NICHT einen Zugang zu M bedeuten. Das PCS MUSS die flexible Nutzung sperren, wenn die Uhrenqualität ungültig ist, und DARF NICHT eine überholte Erlaubnis nach einer Zeitkorrektur wiederherstellen. Ein Neustart MUSS die angenommene Sequenzuntergrenze erhalten, MUSS aber die alte Freigabe verwerfen und einen neuen Befehl sowie eine Wiederscharfschaltung verlangen. Kann die Sequenzuntergrenze nicht ermittelt werden, MUSS das PCS die flexible Nutzung sperren, bis ein neues autorisiertes Inbetriebnahmeverfahren abgeschlossen ist.

## 6 Betriebsverhalten

**FCC-008 — Readiness.** Das PCS MUSS die folgenden booleschen Entscheidungen überwachen und bereitstellen: in Betrieb genommenes Profil und dauerhafter Sequenzzustand gültig; Verbindung zum Netzbetreiber in Ordnung; Uhr in Ordnung; PoC-Messung in Ordnung; Aktorverfügbarkeit ausreichend; unabhängige Überwachungseinrichtung bereit, wenn erforderlich; ausschließliche Regelungshoheit gültig; nachhaltiger Rückfall machbar. Jede Entscheidung MUSS eine dokumentierte Quelle und eine Gültigkeitsdauer haben. Eine fehlende, veraltete oder unsichere erforderliche Entscheidung MUSS als falsch behandelt werden. Erforderliche Aktualisierungen der Messung und der Gesundheit der Verbindung zum Netzbetreiber MÜSSEN innerhalb der Altersgrenzen des Profils liegen. Das PCS MUSS die erforderliche Bereitschaft und den wirksamen Grenzwert mindestens einmal innerhalb jeder erklärten Auswertungsperiode auswerten, einschließlich zur erklärten Fahrplangrenze innerhalb ihrer Zeittoleranz. Die Genauigkeit von Uhr und Messzeit ist gegenüber den erklärten Grenzen zu bewerten. Eine erforderliche Überwachungseinrichtung wird nicht schon dadurch unabhängig, dass ein zweiter Prozess läuft.

**FCC-009 — Startup and arming.** Anlauf und Neustart MÜSSEN unscharf beginnen, ohne aktive Freigabe. Eine ausdrückliche, lokale, autorisierte Wiederscharfschaltung DARF nur angenommen werden, wenn alle erforderlichen Bereitschaftsentscheidungen wahr sind und seit dem Anlauf oder der letzten Störung eine gültige, nicht abgelaufene Freigabe angenommen wurde. Die Wiederscharfschaltung DARF NICHT für sich allein die Obergrenze vergrößern. Eine abgelehnte Wiederscharfschaltung DARF NICHT den bestehenden scharfen Zustand ändern. Das PCS MUSS nur die Kombinationen aus Betriebsart und Grenzwert nach Tabelle 1 umsetzen.

**FCC-010 — Limit selection.** Sind alle Bereitschaftsentscheidungen wahr und ist das PCS scharf, MUSS L der aktuellen Obergrenze der Freigabe innerhalb ihres Gültigkeitsintervalls entsprechen; andernfalls MUSS L gleich F sein. Ist eine Schutzanforderung erforderlich, bleibt die logische Obergrenze F, aber der elektrische Zustand wird durch diese Ausgabe nicht hergestellt. Das PCS MUSS verhindern, dass eine Optimierungs-, Leit- oder Anlagenanforderung L erhöht. Das interne Ziel MUSS die konfigurierte Marge und die erklärten Betriebsbedingungen berücksichtigen; das Ziel ist kein Nachweis der Konformität.

**FCC-011 — Fault handling.** Der Verlust einer erforderlichen Bereitschaftsentscheidung MUSS das PCS unscharf schalten und die aktuelle Freigabe verwerfen, bevor sie weitere flexible Rechte gewähren kann. Das PCS MUSS eine gesondert bewertete Schutzreaktion anfordern, wenn die Gültigkeit von Konfiguration/Sequenz, die Messung, die Aktorfähigkeit, die Überwachungseinrichtung, die Regelungshoheit oder der nachhaltige Rückfall nicht verfügbar ist. Ist nur die Bereitschaft von Verbindung oder Uhr falsch und liegen alle Voraussetzungen für den Rückfall vor, MUSS das PCS eine Rückfallbegrenzung anfordern. Die Erkennung des Verlusts MUSS das Erkennungsbudget des Profils einhalten. Die unabhängige physikalische Reaktion MUSS das gesamte Reaktionsbudget einhalten, gemessen ab dem im Test festgelegten Eintritt der Störung und nicht erst ab dem Alarm des Reglers.

**FCC-012 — Recovery.** Die Wiederherstellung der Kommunikation, der Zeitsynchronisation oder einer anderen Voraussetzung DARF NICHT eine verworfene Freigabe wiederherstellen oder das System automatisch wieder scharf schalten. Das PCS MUSS nach der Rückkehr der Bereitschaft einen neuen gültigen Befehl und eine ausdrückliche autorisierte Wiederscharfschaltung verlangen. Der Höchststand der Sequenznummer MUSS die Störung überdauern. Das PCS MUSS Befehle zurückweisen, solange eine Bereitschaftsentscheidung falsch ist. Der normale Ablauf einer Freigabe ohne Störung schaltet das PCS nicht unscharf; spätere angenommene gültige Freigaben können wirksam werden, solange es scharf bleibt.

**FCC-013 — Ownership and handover.** Die bewertete Installation MUSS sicherstellen, dass nur der autorisierte Regelungspfad den flexiblen Betrieb gewähren oder aufrechterhalten kann. Eine Übertragung der Regelung, eine planmäßige Wartung und eine Abschaltung MÜSSEN vor der Abgabe der Autorität unscharf schalten oder auf einen verifizierten, begrenzten Durchsetzungspfad übergehen; der Empfänger und sein wirksamer Grenzwert MÜSSEN verifiziert werden. Verzögerte Handlungen des früheren Eigentümers DÜRFEN NICHT den angenommenen Grenzwert erhöhen. Die Installation MUSS gemeinsame Abhängigkeiten und die tatsächliche Reaktion der Endstellglieder bewerten.

**Tabelle 1 — Geordnete Auswahl der Betriebsart bei jeder Auswertung.** Von oben nach unten auswerten. Eine restriktivere Schutzfunktion bleibt unabhängig von diesen Betriebsarten maßgebend. Ein festes F ist eine logische Obergrenze, auch wenn eine physikalische Durchsetzung nicht verfügbar ist.

| Bedingung | Betriebsart | L | Scharf / Freigabe |
|---|---|---|---|
| Bereitschaft von Konfiguration/Sequenz, Messung, Aktor, Überwachungseinrichtung, Regelungshoheit oder Rückfall falsch | PROTECTIVE_REQUESTED | F | Falsch / gelöscht |
| Andernfalls Verbindung oder Uhr falsch | FALLBACK | F | Falsch / gelöscht |
| Alles bereit; nicht scharf | INHIBITED | F | Falsch / nur beibehalten, wenn neu angenommen |
| Alles bereit; scharf; Freigabe aktiv | ENFORCING | Obergrenze der Freigabe | Wahr / beibehalten |
| Alles bereit; scharf; keine aktive Freigabe | FALLBACK | F | Wahr / beibehalten bis zum Ablauf |

6.1 Zu einem einzelnen Auswertungszeitpunkt ist zuerst der Neustart anzuwenden; dann Bereitschaft und Ablauf; dann Befehlsvalidierung und atomare Ersetzung; dann die autorisierte Wiederscharfschaltung; dann die Auswahl von Betriebsart und L. Eine Störung zu diesem Zeitpunkt hat Vorrang vor Befehl oder Wiederscharfschaltung. Die Bereitschaft wird ausgewertet, bevor eine physikalische flexible Last freigegeben wird. Das logische Referenzmodell verarbeitet validierte Bereitschaftsentscheidungen und synthetische Zeitstempel; es setzt weder ein reales Gateway noch einen Watchdog noch ein Schutzstellglied um.

## 7 Physikalische Leistung und nachhaltige Zulassung

**FCC-014 — Admission case.** Vor der Freigabe des flexiblen Betriebs MUSS die Installation eine machbare, begrenzte Reaktion für die vereinbarte Dauer und die ungünstigsten bewerteten Bedingungen nachweisen, unter Verwendung der tatsächlich steuerbaren Anlagen, der nutzbaren Energie, der Leistung, der Reaktion und der Reserven. Der Rückfallfall MUSS den nachhaltigen Endzustand nach Erschöpfung eines begrenzten Speichers benennen. Unbekannte oder unzureichende Fähigkeit MUSS den flexiblen Betrieb sperren. Eine Nennleistung auf dem Typenschild oder eine Optimierungsprognose allein DARF NICHT als Fähigkeitsnachweis gelten.

**FCC-015 — Measured response.** Das PCS und seine bewerteten externen Funktionen MÜSSEN die in GP-FCC-02 unabhängig festgelegte elektrische Hüllkurve einhalten. Die gesamte Reaktionszeit umfasst Störungserkennung, Kommunikation, Regelung, Aktorbewegung und Einschwingen. Das Profil MUSS Ereignisbezug, Erkennungsbudget, vollständiges Reaktionsbudget und zulässige Übergangshüllkurve festlegen. Jede Absenkung des Grenzwerts MUSS unabhängig behandelt werden; eine spätere Absenkung DARF NICHT die Frist einer früheren Reaktion verlängern. Eine autorisierte Erhöhung darf nur die jeweils frühere Verpflichtung ersetzen, wenn die neue Erlaubnis tatsächlich gültig wird. Wird kein Übergang ausdrücklich akzeptiert (`transition_allowed=false`), wird keiner angenommen.

**FCC-016 — Measurement assurance.** Die Anlage MUSS am PoC eine unabhängige Referenzmessung für die Verifikation bereitstellen. Messabdeckung, Vorzeichen, Wandlerverhältnisse (CT/VT), Unsicherheit, Zeitabgleich, Intervall, Qualität und Umgang mit fehlenden Daten MÜSSEN verifiziert werden. Eine Quittung, die angeforderte Leistung einer Anlage und die berechnete Batterieleistung DÜRFEN NICHT den gemessenen PoC-Bezug ersetzen. Es ist nicht davon auszugehen, dass das Messgerät genau ist, nur weil zwei Softwareprozesse übereinstimmen.

**FCC-017 — Final action.** Die Installation MUSS die vollständige begrenzte Reaktion verifizieren, einschließlich teilweiser oder fehlgeschlagener Ansteuerung, Ausfall der Reglerausführung oder der Steuerversorgung, Ausfall der erforderlichen Messung und einschlägiger gemeinsamer Abhängigkeiten. Eine Schutzanforderung oder ein Alarm DARF NICHT als erreichte elektrische Konformität behandelt werden. Der Schutzentwurf MUSS die geltenden Anforderungen an Personenschutz, elektrischen Schutz und kritische Lasten einhalten. Lassen sie sich nicht in Einklang bringen, ist die Installation für dieses Profil nicht geeignet.

**FCC-018 — Restoration and service quality.** Das PCS MUSS den aktuellen wirksamen Grenzwert während der Wiederherstellung und des Wiederaufladens einhalten. Das Profil MUSS die zulässige Wiederherstellungsrate und die gesondert bewertete Wiederherstellungsstrategie angeben. Eine angeordnete Erhöhung des internen Leistungsziels DARF NICHT die maximale Erholungsrampe des Profils überschreiten; eine Anlage mit einem anderen erforderlichen Erholungsverfahren muss das genehmigte Zusammenwirken dokumentieren und innerhalb dieser Grenze bleiben. Die Installation MUSS die nutzbare zusätzliche Kapazität, die Dauer der Einschränkung, die Verfügbarkeit, die Energiereserve und die Kundenunterbrechungen getrennt von der Einhaltung des elektrischen Grenzwerts aufzeichnen; eine Konformitätsaussage zu S1 impliziert keine nutzbare Mindestkapazität.

## 8 Nachweise und Entscheidungen

**FCC-019 — Event records.** Das PCS MUSS eine zeitlich abgeglichene Aufzeichnung der Identität von Profil und Konfiguration, der empfangenen Freigabe und des Validierungsergebnisses, der Bereitschaftsübergänge, des wirksamen Grenzwerts, der Betriebsart, der Befehlshandlungen, der abschließenden Rückmeldung, der Zählerproben und der Datenqualität aufbewahren oder exportieren. Quelldaten und abgeleitete Daten MÜSSEN unterscheidbar sein. Unabhängige Testmessungen MÜSSEN getrennt von den vom Regler gemeldeten Messungen aufbewahrt werden.

**FCC-020 — Coverage and uncertainty.** Die Bewertungsstelle MUSS die Beobachtungsregeln in GP-FCC-02 anwenden. Fehlende, veraltete, nicht abgeglichene oder unsichere Daten DÜRFEN NICHT die Konformität belegen. Eine beobachtete Verletzung MUSS sichtbar bleiben, selbst wenn andere Intervalle nicht verifiziert sind. Eine Mittelung der Messung DARF NICHT Verletzungen innerhalb des im Profil festgelegten Beobachtungsfensters verbergen.

**FCC-021 — Evidence integrity and availability.** Nachweise MÜSSEN mit der genau geprüften Implementierung, Konfiguration, Anregung, dem Messgerät und der Zeitbasis verknüpft sein. Die Bewertungsstelle MUSS Prüfsummen und die Aufbewahrungskette der exportierten Aufzeichnungen festhalten. Ein Ausfall der Protokollierung MUSS erklärt werden und DARF NICHT die erforderliche Durchsetzung abschalten. Der Verlust erforderlicher Nachweise MUSS nach der vereinbarten Betriebsrichtlinie behandelt werden; eine Prüfsumme belegt keine physikalische Wahrheit.

**FCC-022 — Separate verdicts.** Der Ergebnisdatensatz MUSS result.schema.json erfüllen und Prüfurteil, beobachteten elektrischen Status, Fähigkeit, Betriebsart und Nachweisqualität unterscheiden. Ein negativer Test kann bestanden werden, weil eine Störung korrekt zurückgewiesen oder behandelt wurde, auch wenn der beobachtete elektrische Status NON_COMPLIANT ist. Keine Testaussage DARF auf einem nicht ausgeführten oder blockierten Test beruhen.

## 9 Bewertung und Lebenszyklus

**FCC-023 — Claim scope.** Der Lieferant MUSS die unterstützte Edition und das unterstützte Profil, die getestete Hardware/Software/Konfiguration, die Schnittstelle, die Installationsgrenze, die Ausschlüsse und die Nachweise erklären. Ein logisches Konformitätstestergebnis ist keine physikalische Typbewertung, keine Anlagenabnahme und kein gesetzliches Zertifikat. Eine Aussage MUSS angeben, welche Bewertungsstufe nach GP-FCC-02 abgeschlossen wurde.

**FCC-024 — Changes.** Der Lieferant und der Anlageneigentümer MÜSSEN eine Änderungsklassifikation führen: A, Parameter innerhalb eines bereits bewerteten Bereichs mit dokumentierter Validierung; B, Verhaltens-/Softwareänderung, die Regressions- und betroffene physikalische Tests erfordert; C, Änderung von Anlage oder Aktor/Topologie, die eine Installationsprüfung und betroffene Inbetriebnahmetests erfordert; D, Änderung des Bewertungsumfangs, die die Entscheidung der unabhängigen Stelle erfordert. Nicht klassifizierte Änderungen MÜSSEN die flexible Freigabe oder die betroffene Aussage bis zur Prüfung aussetzen. Der Netzbetreiber und jede Zertifizierungsstelle behalten ihre eigene Befugnis zur Änderungsgenehmigung.

**FCC-025 — Operational responsibility.** Der Anschlussnehmer MUSS die Verantwortung für den Anschluss und den angenommenen Betriebsplan der Anlage behalten. Der Lieferant MUSS dokumentierte Verfahren für Inbetriebnahme, wiederkehrende Verifikation, Störungsmeldung, Unterstützung und Wiederherstellung der Konfiguration bereitstellen. Der zuständige Netzbetreiber und die unabhängige Bewertungsstelle MÜSSEN ihre eigene Akzeptanz und Anerkennung festlegen. Die Genehmigung der Anlage liegt außerhalb der Befugnis des Verfassers.

## 10 Einführung und Erweiterung

10.1 Umsetzungen dürfen andere interne Darstellungen und Schnittstellen verwenden, wenn sie die S1-Semantik reproduzieren und die erforderlichen Nachweise liefern. S1 legt kein Übertragungsprotokoll, keine Sicherheitsintegritätsstufe, keine Bemessungswerte von Geräten und kein Zertifizierungszeichen fest. Das tatsächliche Fernwirkprofil und seine Sicherheitsbewertung gehören zum Genehmigungsverfahren der Anlage. Für die Umsetzung der kanonischen Datensätze ist kein proprietärer GridPass-Dienst erforderlich.

10.2 Ein künftiges Profil für geplante Freigaben über mehrere Intervalle, bidirektionale Leistung, Randbedingungen für mehrere PoC oder dynamischen Rückfall muss sein eigenes Schema, seine eigene Semantik und seine eigenen Tests festlegen. Es darf nicht unter einer unveränderten Version als S1 dargestellt werden.

## 11 Konformitätserklärung

Eine Umsetzung MUSS angeben, welche anwendbaren FCC-Anforderungen bewertet wurden. Die Konformitätserklärung MUSS jede Anforderung und ihr Prüf- oder Inspektionsergebnis auflisten, einschließlich Ausschlüssen und Hindernissen, und das genaue Profil sowie die Bewertungsgrenze benennen. Nur eine vollständige anwendbare Bewertung kann eine Konformitätsaussage für diesen Umfang stützen. Ein öffentlicher Entwurf, eine Schemavalidierung oder eine bestandene Testreihe des Referenzorakels DARF NICHT als Produktzertifikat oder Anschlusserlaubnis bezeichnet werden.

## Informative Literaturliste

Diese Quellen haben die Trennung von Anforderungen, Datenmodellen und Verifikation beeinflusst. Sie werden nicht vollständig übernommen, und ihr Urheberrecht verbleibt bei den jeweiligen Inhabern. Es wird keine Konformität mit einer EN Abschnitt für Abschnitt behauptet.

- ENA EREC G100 Issue 2 Amendment 2 (April 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification and https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 project record (draft): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Directive (EU) 2024/1711, amendment inserting Article 6a: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edition 1 (18 November 2026), official public scope (North American reference only): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (structure and drafting): https://www.iso.org/directives-and-policies.html
- RFC 2119 and RFC 8174, requirement-level terminology: https://www.rfc-editor.org/info/rfc2119/ and https://www.rfc-editor.org/info/rfc8174/
