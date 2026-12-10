# GP-FCC national annex: worked example

**Illustrative | 10 December 2026**

Exampleland does not exist. This annex shows what a completed national annex looks like, so that a regulator or operator can see the size of the task: about one page of decisions. The values are plausible and are chosen to be consistent with each other; several are taken from the order of magnitude that published European operator rules use (a response within 1 to 3 minutes, a fail-safe state within 15 s). They are not a recommendation. `profile.json` in this folder is a site profile that satisfies this annex.

## A. Identity

| Item | Entry |
|---|---|
| Country and, where applicable, operator or region | Exampleland (fictional). Distribution connections, all operators |
| Issuing body and its authority to issue this annex | Exampleland Energy Regulator, under the national framework for flexible connection agreements |
| GP-FCC edition and profile referenced (for example 0.2, S1) | 0.2, S1 |
| Annex version, date and status (draft, consultation, in force) | 0.1, 10 December 2026, illustrative example |
| Contact for comments | github.com/gridpass/standards/issues |
| Language of the binding text | English |

## B. Legal basis and scope

| ID | Decision | Entry |
|---|---|---|
| NA-01 | National instrument that permits flexible connection agreements (law, grid code, tariff decision, operator rule), with reference | Electricity Act, section on flexible connection agreements (transposing Directive (EU) 2019/944, Article 6a); regulator decision on standard connection terms |
| NA-02 | Customer classes, voltage levels and connection capacities to which the annex applies | Demand and storage connections from 1 MVA to 50 MVA at medium voltage. Smaller and larger connections are outside this annex |
| NA-03 | Who is the "operator" and the "authority" of GP-FCC 01 FCC-004 (distribution operator, transmission operator, a delegated platform) | Operator: the distribution system operator named in the connection agreement. Authority: that operator's control centre, identified by `authority_id` |
| NA-04 | National rules that take precedence over GP-FCC (GP-FCC 01, 2.3), listed by reference | Distribution code (protection, power quality, earthing); occupational safety rules for electrical installations; metering code |
| NA-05 | Functions outside S1 that the national rules require in addition (export limiting, reactive power, phase current; GP-FCC 01, 1.3) and the documents that govern them | Reactive power and voltage: distribution code, chapter on demand facilities. Export limiting, where the site has generation: separate operator requirement |

## C. Nationally determined parameters

Each parameter is a field of the site profile (`schemas/profile.schema.json`). Give a fixed value, a permitted range, or the rule by which the operator sets it for a site. State the rule's source.

| ID | Profile field | Meaning | National value, range or rule |
|---|---|---|---|
| NA-10 | `fallback_w` | How the fallback cap F is derived (for example the firm capacity in the connection agreement) | Firm capacity stated in the connection agreement |
| NA-11 | `max_import_w` | How the maximum cap M is derived | Firm plus flexible capacity stated in the connection agreement |
| NA-12 | `max_allowance_ms` | Longest validity of one allowance | 86 400 000 ms (24 hours). The operator renews the allowance at least every 15 minutes while the link is healthy |
| NA-13 | `detection_budget_ms` | Longest time to detect loss of a readiness condition | At most 15 000 ms |
| NA-14 | `response_budget_ms` | Longest time from the event to import at or below the reduced limit, detection included | At most 60 000 ms. The operator may agree up to 180 000 ms for process loads that cannot move faster, recorded in the site profile |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Whether import may stay above the reduced limit during the response budget, and the ceiling that then applies | Allowed. The ceiling during the response budget is the previous limit, never above `max_import_w` |
| NA-16 | `measurement_interval_ms` | Averaging interval of the reference measurement | 1 000 ms |
| NA-17 | `max_uncertainty_w`, `margin_w` | Permitted measurement uncertainty and the minimum control margin | Uncertainty at most 1% of `max_import_w`; margin at least twice the uncertainty |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Evaluation period and maximum ages of measurement and operator-path health | Evaluation period at most 1 000 ms; measurement age at most 2 000 ms; operator-path health age at most 10 000 ms |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Time quality | Clock error at most 500 ms against UTC; alignment error at most 100 ms |
| NA-20 | `max_recovery_ramp_w_per_s` | Fastest permitted increase of import after a restriction ends | At most 10% of `max_import_w` per minute, unless the operator agrees a faster ramp for the site |

## D. Interface, measurement and protection

| ID | Decision | Entry |
|---|---|---|
| NA-30 | Telecontrol interface that carries the allowance (protocol, edition, operator profile) and its mapping to the canonical command (`schemas/command.schema.json`) | IEC 60870-5-104 over the operator's telecontrol network, operator interoperability profile edition 3. Setpoint command maps to `cap_w`; validity is carried in a companion information object; the gateway builds the canonical command |
| NA-31 | How the origin of a command is validated and which security requirements apply (FCC-004) | Origin is validated by the telecontrol network's mutual authentication (IEC 62351-3). The gateway rejects commands from any other source. Security assessment under the national rules for operators of essential services |
| NA-32 | Accepted time sources and the clock-loss policy (FCC-007) | Network time from the operator's telecontrol network or a satellite time receiver. If time quality is lost for more than 60 s, the clock readiness decision becomes false |
| NA-33 | Reference instrument: required accuracy class, ownership, and whether the billing meter may serve (FCC-016) | Class 0.5S or better, installed at the connection point. The operator's billing meter may serve if it delivers 1 s values to the assessor |
| NA-34 | When an independent protective function is required, and which final actions are permitted (FCC-011, FCC-017) | Always required above 10 MVA. Below that, required unless the operator accepts the site's fallback case. Permitted final action: opening the breaker of the flexible loads; opening the main incomer only where the connection agreement says so |
| NA-35 | Rearm: who may authorise it and by what means (FCC-009, FCC-012) | The site's authorised operating staff, locally or through the site control room, after the operator has confirmed the link. No automatic rearm |

## E. Assessment and lifecycle

| ID | Decision | Entry |
|---|---|---|
| NA-40 | Assessment levels of GP-FCC 02 (L0 to L3) required before operation, per customer class | L0 and L1 for every controller model. L2 once per controller model and firmware line. L3 for every site before first flexible operation |
| NA-41 | Bodies recognised to assess, and the basis of that recognition | Conformity assessment bodies accredited by the national accreditation body for electrical control equipment. L3 may be witnessed by the operator instead |
| NA-42 | Whether a type assessment (L2) by a recognised body in another country is accepted | Accepted, for the same edition, profile, hardware and firmware. L3 is always done on site |
| NA-43 | Periodic verification interval and what triggers reassessment (FCC-024) | Proof test every 12 months. Reassessment after a class B, C or D change |
| NA-44 | Evidence retention period, who may access records, and the data-protection basis (FCC-019, FCC-021) | Event records kept 5 years. Access: site owner, operator, regulator on request. Records hold no personal data |
| NA-45 | Reporting of incidents and of non-compliant intervals: to whom, how fast (FCC-025) | Non-compliant interval: reported to the operator within 1 working day. Loss of the protective function: reported immediately and flexible operation stops |
| NA-46 | Consequence of a non-compliant interval under the connection agreement (reference only; commercial terms stay outside GP-FCC) | Connection agreement, clause on breach of flexible conditions |

## F. What an annex cannot change

An annex sets values and names authorities. It does not alter the behaviour that makes two implementations interchangeable. The following hold in every country (GP-FCC 01, 2.3):

1. An invalid, late, replayed or unauthenticated command never relaxes a limit (FCC-005).
2. A new accepted allowance replaces the previous one completely (FCC-006).
3. Without a valid, active allowance and full readiness, the limit is the fallback cap F (FCC-007, FCC-010).
4. Loss of a readiness condition disarms the controller and discards the allowance (FCC-011).
5. Nothing is restored automatically: a fresh command and an authorised rearm are needed (FCC-012).
6. Compliance is judged from an independent measurement at the point of connection, with uncertainty counted against the site (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. Test verdict, electrical status and evidence quality are recorded separately (FCC-022).

A national need that conflicts with one of these is a comment on the specification, not an annex entry. Raise it as an issue so that the next edition can settle it for everyone.

## G. Deviations and open points

| Clause or field | National deviation or open question | Reason | Raised upstream (issue link) |
|---|---|---|---|
| GP-FCC 01, 1.2 | The national framework lets the agreement define flexible capacity by time blocks over the year. S1 carries one allowance at a time, so the operator sends each block as a new allowance | Directive (EU) 2019/944, Article 6a(2) | DISPOSITIONS.md, E-07 |
