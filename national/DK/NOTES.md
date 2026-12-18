# Denmark: editor's working notes toward a national annex

**Informative | Not a national annex | 18 December 2026**

These notes are written by the GP-FCC editor. No Danish authority, operator or standards committee has issued, reviewed or endorsed them. They record what the Danish texts already decide for a flexible connection controller, mapped to the entries of `NATIONAL_ANNEX_TEMPLATE.md`, and what is still open. A national annex for Denmark belongs to the Danish body that issues it.

Not legal advice. Sources were read on 18 December 2026 and can change. The order was read in a third-party rendering because the official page did not load without scripts; check the official text before relying on a paragraph number.

## Sources

| Short name | Document | Status | Link |
|---|---|---|---|
| Order | Executive Order 890 of 9 October 2026 on flexible connection agreements (Bekendtgørelse om fleksible tilslutningsaftaler). In force 19 October 2026; repeals Order 23 of 13 January 2025 | In force | [retsinformation.dk](https://www.retsinformation.dk/eli/lta/2026/890) |
| DSO terms | Terms and conditions for connection of demand facilities with limited grid access (industry guidance notified to the regulator by Green Power Denmark) | Taken note of by the regulator | [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf) |
| TSO method | Energinet, limited grid access in relation to the transmission grid for demand facilities in the distribution grid, document 23/06533-36, 26 April 2024 | Notified to the regulator for approval; approval not checked by us | [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |

## What the order says

- Section 11: a grid user connected under a flexible connection agreement must install a certified power control system. The system is defined as one whose properties and performance are specified in the operators' methods and which lets the user's offtake and feed-in be controlled or limited.
- Section 9, item 8: the operators' methods must contain those specifications.
- Section 12 and section 15(2): operators report their methods for temporary flexible connections, and the changes to methods already approved, to the regulator by 1 January 2027.
- The order names no certifier, no standard, no test procedure, no response time and no accuracy.

So 1 January 2027 is a filing date for operator methods. It does not open a certification scheme, and on the date of these notes there is no Danish certificate to apply for.

## Annex entries the Danish texts already answer

| ID | What the texts give | Source |
|---|---|---|
| NA-01 | The order, issued under the Electricity Supply Act | Order |
| NA-02 | Demand supplied from the distribution grid and connected at 10 kV or above | TSO method, 2.1 |
| NA-03 | The transmission operator's control centre sends the instruction to the distribution operator, which passes it to the customer by its own channel | TSO method, 3.1 |
| NA-10, NA-11 | F corresponds to the part with full access and M to that part plus the interruptible part. The texts do not use these terms, and they measure the interruptible part on its own meter (see open point 1) | TSO method, 3.1.1 |
| NA-14 | Reduction carried out within 12.5 minutes of the instruction, which is 750 000 ms. The interruptible part must be able to go to 0 MW | TSO method, 3.1.3 |
| NA-33 | Separate metering of the interruptible part, read online by the distribution operator | TSO method, 3.1.1; DSO terms |
| NA-34 | Loss of the remote signal disconnects the installation. In a critical situation the whole installation may be disconnected at the connection point | DSO terms; TSO method |
| NA-43 | The operator may test interruptibility without notice, at most once per calendar year | TSO method, 3.5.1 |
| NA-46 | A site that does not reduce, in operation or in a test, may be moved to full access | TSO method, 3.5.2 |

## Entries still open

NA-12, NA-13, NA-15 to NA-20, NA-30 to NA-32, NA-35, NA-40 to NA-42, NA-44 and NA-45. In particular nothing in the texts we read sets a detection time, a measurement interval or uncertainty, the telecontrol protocol, who may rearm, which assessment is required or who may certify.

## Open points

1. **Boundary.** The Danish texts meter the interruptible part separately and require it to be electrically separated from the part with full access. S1 judges one measurement at the point of connection. Recorded as E-08 in `DISPOSITIONS.md`.
2. **Operator test.** The yearly test is run by the operator. NA-43 covers the site's own periodic verification. Recorded as E-09.
3. **On/off control.** Where the distribution operator can only switch on or off, a partial reduction becomes a full one. In S1 that is the withdrawal of the allowance. Recorded as E-10.
4. **The existing methods predate the order.** They must be brought into line by 1 January 2027, so the values above can change.

## Questions for the Danish operator or regulator

1. Where will the specifications required by section 9, item 8 be published, and when?
2. Who certifies the power control system under section 11, and on what basis is that body recognised?
3. Is a type assessment of the controller accepted, or must the complete installation be assessed at each site?
4. Is an assessment from another Member State accepted?
5. Is compliance read at the connection point or on the separate meter of the interruptible part?
