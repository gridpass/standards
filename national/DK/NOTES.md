# Denmark: editor's working notes toward a national annex

**Informative | Not a national annex | 18 December 2026**

These notes are written by the GP-FCC editor. No Danish authority, operator or standards committee has issued, reviewed or endorsed them. They record what the Danish texts already decide for a flexible connection controller, mapped to the entries of `NATIONAL_ANNEX_TEMPLATE.md`, and what is still open. A national annex for Denmark belongs to the Danish body that issues it.

Not legal advice. Sources were read on 18 December 2026 and can change. The order was read in a third-party rendering because the official page did not load without scripts; check the official text before relying on a paragraph number.

## Sources

| Short name | Document | Status | Link |
|---|---|---|---|
| Order | Executive Order 890 of 9 October 2026 on flexible connection agreements (Bekendtgørelse om fleksible tilslutningsaftaler). In force 19 October 2026; repeals Order 23 of 13 January 2025 | In force | [retsinformation.dk](https://www.retsinformation.dk/eli/lta/2026/890) |
| DSO terms | Terms and conditions for connection of demand facilities with limited grid access (industry guidance notified to the regulator by Green Power Denmark) | Taken note of by the regulator | [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf) |
| TSO method | Energinet, limited grid access in relation to the transmission grid for demand facilities in the distribution grid, document 23/06533-36, 26 April 2024. Covers demand connected in distribution grids | Notified to the regulator for approval; approval not checked by us | [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| TSO draft terms | Energinet, terms for system users with demand in the transmission grid under an agreement on temporary limited grid access, document 26/24408-19, 27 November 2026. Covers demand connected directly to the transmission grid | Consultation draft. The effective date is a placeholder; it enters into force only after the regulator approves it | [Energinet](https://www.energinet.dk/media/ewpdlvl2/horingsversion-vilkarsdokument-midlertidigt-tso-bna-for-forbrug.pdf) |

## What the order says

- Section 11: a grid user connected under a flexible connection agreement must install a certified power control system. The system is defined as one whose properties and performance are specified in the operators' methods and which lets the user's offtake and feed-in be controlled or limited.
- Section 9, item 8: the operators' methods must contain those specifications.
- Section 12 and section 15(2): operators report their methods for temporary flexible connections, and the changes to methods already approved, to the regulator by 1 January 2027.
- The order names no certifier, no standard, no test procedure, no response time and no accuracy.

The TSO draft terms, written seven weeks after the order, contain no clause on a certified power control system and name no certifier. They require remote control of active power that can follow a setpoint or a maximum offtake (section 7).

So 1 January 2027 is a filing date for operator methods. It does not open a certification scheme, and on the date of these notes there is no Danish certificate to apply for.

## Annex entries the Danish texts already answer

| ID | What the texts give | Source |
|---|---|---|
| NA-01 | The order, issued under the Electricity Supply Act | Order |
| NA-02 | Demand supplied from the distribution grid and connected at 10 kV or above. A separate draft covers demand connected directly to the transmission grid | TSO method, 2.1; TSO draft terms, 1 |
| NA-03 | The transmission operator's control centre sends the instruction to the distribution operator, which passes it to the customer by its own channel | TSO method, 3.1 |
| NA-10, NA-11 | F corresponds to the part with full access and M to that part plus the interruptible part. The texts do not use these terms, and they measure the interruptible part on its own meter (see open point 1) | TSO method, 3.1.1 |
| NA-14 | Reduction carried out within 12.5 minutes of the instruction, which is 750 000 ms. The interruptible part must be able to go to 0 MW. For transmission-connected demand the draft adds automatic reductions carried out in under 1 minute, which is below 60 000 ms | TSO method, 3.1.3; TSO draft terms, 8(7) |
| NA-33 | Separate metering of the interruptible part, read online by the distribution operator. Transmission-connected demand: online metering of the curtailable offtake | TSO method, 3.1.1; DSO terms; TSO draft terms, 8(8) |
| NA-34 | Loss of the remote signal disconnects the installation. In a critical situation, or when an instruction is not followed, the whole installation may be disconnected at the connection point. The TSO draft terms do not address loss of communication | DSO terms; TSO method; TSO draft terms, 16 |
| NA-43 | The operator may test interruptibility without notice, at most once per calendar year. The draft for transmission-connected demand names what is tested (monitoring, communication, receipt of the limitation signal, the ability to reduce offtake as instructed), normally once per connection point per calendar year and more often after a fault, a breach or a change. It gives no pass criterion, meter or time resolution | TSO method, 3.5.1; TSO draft terms, 15 |
| NA-46 | A site that does not reduce, in operation or in a test, may be moved to full access. Transmission-connected demand: after an order for a gross or repeated breach, coercive fines or a cap of 0 MW | TSO method, 3.5.2; TSO draft terms, 17 |

## Entries still open

NA-12, NA-13, NA-15 to NA-20, NA-30 to NA-32, NA-35, NA-40 to NA-42, NA-44 and NA-45. In particular nothing in the texts we read sets a detection time, a measurement interval or uncertainty, the telecontrol protocol, who may rearm, which assessment is required or who may certify.

## Open points

1. **Boundary.** The Danish texts meter the interruptible part separately and require it to be electrically separated from the part with full access. S1 judges one measurement at the point of connection. Recorded as E-08 in `DISPOSITIONS.md`.
2. **Operator test.** The yearly test is run by the operator. NA-43 covers the site's own periodic verification. Recorded as E-09.
3. **On/off control.** Where the distribution operator can only switch on or off, a partial reduction becomes a full one. In S1 that is the withdrawal of the allowance. Recorded as E-10.
4. **The existing methods predate the order.** They must be brought into line by 1 January 2027, so the values above can change.
5. **Market obligation for transmission-connected demand.** Under the draft, all curtailable offtake must be offered as downward-regulation bids in the manual frequency restoration reserve market, per facility, through a supplier whose balance responsible party supports that market. The site must apply for prequalification, and the arrangement lasts at most 3 years from entry into force (TSO draft terms, 18 and 19). GP-FCC stays out of markets, so this is outside an annex, but a site cannot be enabled in Denmark at transmission level without it. How a market activation and an S1 allowance relate at the same connection point is not settled.
6. **No pass criterion.** Neither text says which measurement, over which interval, decides whether a reduction was delivered. That is the gap GP-FCC 02 addresses.

## Questions for the Danish operator or regulator

1. Where will the specifications required by section 9, item 8 be published, and when?
2. Who certifies the power control system under section 11, and on what basis is that body recognised?
3. Is a type assessment of the controller accepted, or must the complete installation be assessed at each site?
4. Is an assessment from another Member State accepted?
5. Is compliance read at the connection point or on the separate meter of the interruptible part?
6. In the operator's test, which measurement and which averaging interval decide whether the reduction was delivered, and is a test report issued?
7. For transmission-connected demand, must the balancing-market prequalification be complete before the connection is energised, and does it replace or add to the certification under section 11 of the order?
