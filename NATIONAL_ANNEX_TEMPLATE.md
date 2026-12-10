# GP-FCC national annex template

**Informative | Edition 0.2.1 | 10 December 2026**

GP-FCC 01 fixes the behaviour of a flexible connection controller and leaves the numbers to a profile (GP-FCC 01, 4.2: "There are no universal S1 response-time or excursion limits"). A national annex is where a regulator, a system operator or a national standards committee sets those numbers and names the national rules that apply. One annex per country, or per operator where national rules leave the choice to operators.

Copy this file to `national/<country code>/ANNEX.md`, fill every row, and send it as a pull request or publish it yourself. An empty row means "not decided"; a site profile cannot rely on an undecided parameter.

## A. Identity

| Item | Entry |
|---|---|
| Country and, where applicable, operator or region | |
| Issuing body and its authority to issue this annex | |
| GP-FCC edition and profile referenced (for example 0.2, S1) | |
| Annex version, date and status (draft, consultation, in force) | |
| Contact for comments | |
| Language of the binding text | |

## B. Legal basis and scope

| ID | Decision | Entry |
|---|---|---|
| NA-01 | National instrument that permits flexible connection agreements (law, grid code, tariff decision, operator rule), with reference | |
| NA-02 | Customer classes, voltage levels and connection capacities to which the annex applies | |
| NA-03 | Who is the "operator" and the "authority" of GP-FCC 01 FCC-004 (distribution operator, transmission operator, a delegated platform) | |
| NA-04 | National rules that take precedence over GP-FCC (GP-FCC 01, 2.3), listed by reference | |
| NA-05 | Functions outside S1 that the national rules require in addition (export limiting, reactive power, phase current; GP-FCC 01, 1.3) and the documents that govern them | |

## C. Nationally determined parameters

Each parameter is a field of the site profile (`schemas/profile.schema.json`). Give a fixed value, a permitted range, or the rule by which the operator sets it for a site. State the rule's source.

| ID | Profile field | Meaning | National value, range or rule |
|---|---|---|---|
| NA-10 | `fallback_w` | How the fallback cap F is derived (for example the firm capacity in the connection agreement) | |
| NA-11 | `max_import_w` | How the maximum cap M is derived | |
| NA-12 | `max_allowance_ms` | Longest validity of one allowance | |
| NA-13 | `detection_budget_ms` | Longest time to detect loss of a readiness condition | |
| NA-14 | `response_budget_ms` | Longest time from the event to import at or below the reduced limit, detection included | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Whether import may stay above the reduced limit during the response budget, and the ceiling that then applies | |
| NA-16 | `measurement_interval_ms` | Averaging interval of the reference measurement | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Permitted measurement uncertainty and the minimum control margin | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Evaluation period and maximum ages of measurement and operator-path health | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Time quality | |
| NA-20 | `max_recovery_ramp_w_per_s` | Fastest permitted increase of import after a restriction ends | |

## D. Interface, measurement and protection

| ID | Decision | Entry |
|---|---|---|
| NA-30 | Telecontrol interface that carries the allowance (protocol, edition, operator profile) and its mapping to the canonical command (`schemas/command.schema.json`) | |
| NA-31 | How the origin of a command is validated and which security requirements apply (FCC-004) | |
| NA-32 | Accepted time sources and the clock-loss policy (FCC-007) | |
| NA-33 | Reference instrument: required accuracy class, ownership, and whether the billing meter may serve (FCC-016) | |
| NA-34 | When an independent protective function is required, and which final actions are permitted (FCC-011, FCC-017) | |
| NA-35 | Rearm: who may authorise it and by what means (FCC-009, FCC-012) | |

## E. Assessment and lifecycle

| ID | Decision | Entry |
|---|---|---|
| NA-40 | Assessment levels of GP-FCC 02 (L0 to L3) required before operation, per customer class | |
| NA-41 | Bodies recognised to assess, and the basis of that recognition | |
| NA-42 | Whether a type assessment (L2) by a recognised body in another country is accepted | |
| NA-43 | Periodic verification interval and what triggers reassessment (FCC-024) | |
| NA-44 | Evidence retention period, who may access records, and the data-protection basis (FCC-019, FCC-021) | |
| NA-45 | Reporting of incidents and of non-compliant intervals: to whom, how fast (FCC-025) | |
| NA-46 | Consequence of a non-compliant interval under the connection agreement (reference only; commercial terms stay outside GP-FCC) | |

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
| | | | |
