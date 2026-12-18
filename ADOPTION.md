# Moving a country to flexible connection agreements

**A guide for ministries, regulators and system operators | Informative | Edition 0.2.1 | 10 December 2026**

This guide is not legal advice. Legal and national facts were read from the cited sources on 10 December 2026 and can change; check the source before relying on a row.

## 1 The gap this specification fills

Grid capacity for new factories, data centres, chargers and storage is short in much of Europe. A flexible connection agreement lets a site connect now, on the condition that it limits its power when the network is constrained.

EU law already asks for this. Directive (EU) 2024/1711 added Article 6a to Directive (EU) 2019/944. The regulatory authority, or another competent authority, "shall develop a framework for transmission system operators and distribution system operators to offer the possibility of establishing flexible connection agreements in areas where there is limited or no network capacity availability for new connections". The same article ends with one technical sentence:

> "The system user connecting through a flexible grid connection shall be required to install a power control system that is certified by an authorised certifier."

The Directive defines neither "power control system" nor "authorised certifier". In the national texts we read, only the Dutch implementation bill and the Danish executive order on flexible connection agreements repeat the certified-controller requirement, and none says what the controller must do, how fast, what happens when the link to the operator fails, or how compliance is measured. Each operator therefore writes its own answer, each manufacturer builds to several, and a certificate from one country means nothing in the next.

GP-FCC is a ready answer to that sentence: a behaviour contract for the power control system (GP-FCC 01) and a method to assess it (GP-FCC 02). It is open, free to use and not tied to any vendor or protocol.

## 2 Who decides what

| Question | Decided by | Where it is written |
|---|---|---|
| May operators offer flexible connections, to whom, and when do they become firm? | Legislator and regulator | National framework under Article 6a |
| How much capacity is firm and how much flexible, in which time blocks, at what network charge? | Operator and customer, within the framework | Connection agreement |
| What must the customer's controller do when it receives a limit, loses the link, restarts or fails? | **GP-FCC 01** | Requirements FCC-001 to FCC-025 |
| How fast, how accurate, over which interface, with which meter? | Regulator or operator | National annex (see `NATIONAL_ANNEX_TEMPLATE.md`) |
| How is a controller assessed, and what evidence shows a limit was kept? | **GP-FCC 02** | Levels L0 to L3, procedures P01 to P07 |
| Who may assess and certify? | Member State | National annex, entries NA-41 and NA-42 |
| What does a breach cost? | Operator and customer | Connection agreement, outside GP-FCC |

The specification stays out of capacity allocation, tariffs and markets on purpose. A country can adopt it without changing any of those.

## 3 The transition in six steps

1. **Set the framework.** Transpose Article 6a: who may be offered a flexible connection, the criteria for conversion to firm, and when a flexible agreement may be permanent.
2. **Reference a behaviour specification.** In the framework or in the operators' connection terms, name the technical specification that the power control system must meet. Section 4 gives model wording.
3. **Fill the national annex.** Set the nationally determined values: response time, measurement accuracy, the interface that carries the limit, the fallback rule. The template lists every decision, 29 in total. A first version can cover one customer class at one voltage level.
4. **Name the assessors.** Decide which bodies may assess a controller and whether an assessment from another Member State is accepted. Mutual acceptance of the type assessment (level L2) is what makes a common specification worth having.
5. **Pilot.** Run a small number of real connections with one or two operators. Publish the national annex, the assessment results and the problems found. Send the problems upstream as comments on the specification.
6. **Make it the default.** Put the reference into the standard connection terms, set a date from which new flexible connections follow it, and review the annex each year.

Steps 2 to 4 need no new law in most systems; they sit in operator terms approved by the regulator.

## 4 Model reference text

Illustrative wording for a regulator's framework or an operator's connection terms. Adapt it to national drafting practice.

> **Power control system.** (1) A system user connected under a flexible connection agreement shall install and maintain a power control system that conforms to GP-FCC, edition [edition], profile [profile], as completed by the national annex [reference].
>
> (2) Conformity shall be demonstrated by an assessment at the levels required by the national annex, carried out by a body recognised under [national rule]. A type assessment issued in another Member State under the same edition and profile shall be accepted for the parts that the national annex does not change.
>
> (3) The system operator shall state the limit, its validity period and the fallback capacity in the form defined by GP-FCC. Compliance with a limit shall be determined from measurement at the connection point, by the method of GP-FCC 02.
>
> (4) This clause does not replace the protection, safety and power quality requirements that apply to the connection.

A reference must name an exact edition. GP-FCC is today a working draft; a pilot may reference it, and binding general terms should wait for a stable edition (section 7).

## 5 Where Europe stands

The Commission's guidance on efficient and timely grid connections (C/2025/6703, December 2025) counts 15 Member States with some form of flexible connection agreement, in operation or in preparation. The table shows what the customer's equipment is required to do, for demand connections, in the texts we could open. The requirements differ in kind, not only in value.

| Country | Instrument | What the customer's equipment must do | Source |
|---|---|---|---|
| Netherlands | Regulator code decisions on non-firm transport rights; implementation bill 36 990 | Bill: a certified power control system behind the transfer point. Current practice: transport right for at least 85% of hours, restriction announced a day ahead, no device specification | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Germany | Energy Industry Act, section 17(2b), flexible grid connection agreement; section 14a for small controllable loads | The agreement contains technical requirements for limiting withdrawal or injection, set per operator | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Austria | Electricity Industry Act 2025, sections 103 and 104 | Static or dynamic setpoint for net power at the connection point, signalled by the operator | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Belgium, Flanders | Operator product for medium-voltage connections from 100 kVA | Telecontrol cabinet, real-time reduction signal, response within 3 minutes, undervoltage relay, yearly test | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Belgium, Wallonia | Standard medium-voltage contracts approved in June 2026 | Firm plus flexible capacity; flexible part inactive until operators have real-time control | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Denmark | Executive Order 890/2026 on flexible connection agreements; operator terms for connection with limited grid access | Order: a certified power control system, its properties and performance left to the operators' methods. Operator terms: operator can disconnect or reduce the installation; loss of the remote signal disconnects it; separate metering. Transmission operator's notified method for demand in distribution grids: reduction within 12.5 minutes, a test at most once per calendar year | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Poland | Energy Law as amended in 2026, flexible connection agreement | Not specified in the statute; left to connection conditions | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| France | Transmission operator's optimised connection offer | A seasonal timetable of hours in which injection or withdrawal is not allowed; no live signal | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Finland | Transmission operator's conditional connection agreement, in preparation | Operator control signals, direct control link, real-time measurements | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Ireland | Large energy users connection policy, December 2025 | Operators may reduce import capacity or move it to non-firm status; no controller specification | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Sweden | Transmission operator study on conditional agreements, June 2025 | Load reduction when overload threatens; no signal or device specification | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Great Britain (outside the EU) | Engineering Recommendation G100, import and export limitation schemes | Excursion corrected within 1 minute by default; fail-safe state within 15 s of a failure; type testing | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

Spain, Italy, Portugal and Hungary also have or are preparing instruments; we have not yet read their primary texts for demand connections and leave them out. Corrections and additions are welcome as issues.

## 6 Relation to existing standards

GP-FCC does not replace a grid code, a protection standard or a communication protocol. It defines the behaviour between them.

- **Communication protocols** (IEC 60870-5-104, IEC 61850, OpenADR 3, national real-time interfaces) carry the limit. The national annex names the protocol and maps it to the GP-FCC allowance (entry NA-30).
- **prEN 50763** (CENELEC, in enquiry in 2026) covers the assessment of flexibility services from the network perspective. It concerns services, not the controller of a flexible connection. A clause-by-clause comparison is open work.
- **CLC/prTS 50783-1** (requirements for dispatchable loads, new project) is the nearest European work item on load-side control. Its text is not yet public.
- **ENA EREC G100** is the most complete existing national rule for import limitation. GP-FCC adopts its separation of operating states, type verification and installation verification.

We found no European or international work item on the power control system of Article 6a or on its certification. If one exists, tell us.

## 7 From draft to standard

A government should not have to depend on one company's document. The planned route:

1. **Public review** of this draft, open until 8 January 2027, with every comment and its disposition published.
2. **Pilots and independent implementations.** A later edition is called stable only after at least two independently built implementations and one assessed installation.
3. **A CENELEC Workshop Agreement.** A workshop is open to any interested party, is run by a national committee, and yields a document valid for 3 years that can later become a Technical Specification or a European Standard. A national committee has to host it; operators and regulators who want this route can say so in an issue.
4. **Handover.** Once a recognised body carries the work, that body's text prevails and this repository becomes its test suite.

## 8 What this draft does not yet give you

- The first profile, S1, covers one connection point, active-power import, one time-limited allowance at a time and a fixed fallback. Time-block schedules for a whole year, export limits and several feeders need a later profile.
- No hardware or site has been assessed against it. The 36 reference tests are offline and synthetic.
- No assessment body has agreed to certify against it.
- The translations are machine-assisted and not yet reviewed by native-speaking engineers. The English text prevails.
