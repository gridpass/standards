# GP-FCC 01 — Flexible Connection Control

**Functional and conformance specification | Public working draft 0.2 | 9 December 2026**

Status: proposed GridPass technical specification. Not an EN, national grid code, recognised certification scheme, installation approval or declaration of conformity. No equipment is certified by this document. Published for public technical review. External review remains open. Normative text is in clauses 1–11 and the schemas listed in clause 2; background and examples are informative unless expressly designated otherwise.

## 1 Scope

1.1 This specification defines the observable behaviour of a customer-side power control system (PCS) enforcing flexible active-power import limits at one declared point of connection (PoC). It defines a common control contract, a site-profile data model, and a conformance evidence method. A PCS may use different local controllers, load controls or storage, provided the assessed system delivers the required behaviour.

1.2 The first profile, **S1**, supports a fixed fallback import cap and a single, time-limited, operator-authorised import allowance. Only positive net active-power import is controlled by this profile. A new accepted allowance replaces the preceding allowance atomically. More complex schedules can be implemented by a future profile; this version does not claim interoperability with any particular wire protocol.

1.3 S1 SHALL NOT be used as the sole control function where a connection requires export limiting, phase-current or apparent-power limitation, voltage or reactive-power regulation, multiple independently constrained feeds, or emergency limits below the declared fallback. Such constraints SHALL be covered by separately accepted functions and their interaction SHALL be assessed at installation. Independent electrical and personnel protections are outside the protocol and remain effective. This document does not allocate capacity, define market settlement, or authorise live operation.

## 2 Normative documents and language

2.1 The following files belong to this edition: GP-FCC-01.md (functional behaviour); GP-FCC-02.md (test and assessment method); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. The reference profile, test vectors and offline oracle are explanatory implementation aids, not a normative controller implementation. If the aids conflict with the normative clauses or schemas, report the discrepancy; no conformance claim may rely on the conflicting portion until resolved. If text and a normative schema conflict, the affected assertion is blocked until an editorial correction.

2.2 SHALL means mandatory; SHALL NOT means prohibited; SHOULD means recommended with a recorded reason for departure; MAY means permitted. These words have normative force only when capitalised. Numbered requirement IDs identify testable assertions. Conformance is claimed against this exact edition and a named profile, not against an unversioned document or a brand.

2.3 The external references in the informative bibliography guide adoption. Applicable law, operator connection documents and their binding safety requirements take precedence. An incompatibility SHALL block an S1 installation claim until it is resolved; an operator profile cannot silently override an invariant.

## 3 Terms and quantities

| Term | Definition |
|---|---|
| PoC | The single electrical boundary identified in the site profile, including the meter and all conductors within its assessed measurement coverage. |
| Import power P | Signed active power at the PoC, positive into the customer site; negative indicates export. Unit: integer W for commands. |
| F | Agreed fallback upper import cap in W. This cap is not a promise of supply or permission to operate other electrical equipment. |
| M | Maximum contracted upper import cap in W within S1; F ≤ M. |
| Allowance | A validated operator-originated cap and a half-open UTC validity interval [from, until). |
| Effective limit L | Logical upper import limit calculated from the accepted allowance, readiness and operating mode. |
| Control target | Internal actuator control objective. It can be more restrictive than L to account for uncertainty and dynamics. |
| Transition window | An explicitly accepted, bounded period to reach a reduced cap, never authorising an excursion above the separately applicable absolute limit. |
| Protective request | Request to the separately assessed protective function. It is not evidence that electrical isolation or a bounded import state occurred. |
| Readiness | Verified configuration, measurements, asset capability, fallback capability, control ownership, guard availability and required authority inputs. |
| Test verdict | PASS, FAIL, BLOCKED or UNVERIFIED for a named assertion under stated test conditions. |
| Electrical status | COMPLIANT, NON_COMPLIANT or UNVERIFIED against an independently defined electrical envelope. Not equivalent to test verdict. |

## 4 System boundary and site profile

**FCC-001 — Boundary.** The supplier SHALL identify the PCS, gateway, measured PoC, final control elements, protection interfaces, firmware, configuration and external dependencies. The site profile SHALL identify the connection holder, operator and binding connection document. The supplier SHALL declare separately assessed functions required by 1.3.

**FCC-002 — Profile validation.** A profile SHALL conform to the profile schema and semantic rules in 4.1. Required fields SHALL NOT be inferred from absent data. A laboratory profile SHALL be designated LAB; it SHALL NOT be used to authorise an installed connection. An operational profile SHALL be designated SITE and include identified approval records. An approval reference string alone does not demonstrate approval.

**FCC-003 — Units and boundary.** The PCS SHALL interpret caps as nonnegative integer W at the named PoC, with positive import sign. A gateway SHALL convert other units exactly or reject an unrepresentable or ambiguous value. MVA, current and active power SHALL NOT be treated as interchangeable. All time fields in commands SHALL be integer UTC Unix milliseconds; the interval includes its start and excludes its end. Duration timers SHALL use a monotonic time basis.

4.1 The following semantic checks supplement the JSON Schema. `fallback_w` SHALL be ≤ `max_import_w`. `margin_w` SHALL be ≤ `fallback_w`. The declared maximum uncertainty SHALL be ≤ `margin_w`. The measurement interval SHALL be ≤ the detection and response budgets. The evaluation period and maximum measurement and operator-health ages SHALL be ≤ the detection budget. The maximum clock error and time-alignment error SHALL be less than the measurement interval; the assessor SHALL account for them when resolving boundary samples. Detection budget SHALL be ≤ the total response budget. The transition absolute ceiling SHALL be ≤ `max_import_w` and ≥ `fallback_w`. The authority identifier and epoch SHALL match the commissioned profile. A SITE profile SHALL specify document references for the allowed transition, measurement method, fallback feasibility, protection coordination and independent assessment scope. If any of these conditions is unresolved, flexible operation SHALL remain inhibited.

4.2 Profiles establish values for a particular test or site. There are no universal S1 response-time or excursion limits. The supplied LAB-S1-01 values are synthetic and SHALL NOT be treated as grid-code requirements.

## 5 Operator allowance contract

**FCC-004 — Authority.** A PCS SHALL accept an allowance only through the authority and connection mapping commissioned in its profile. The transport adapter SHALL supply an independently justified origin-validation result. JSON fields are identifiers, not authentication. The supplier SHALL document trust establishment, security lifecycle, clock quality and loss detection for the actual interface.

**FCC-005 — Valid command.** The canonical command SHALL satisfy command.schema.json; match profile connection, authority and epoch; have sequence greater than the retained accepted high-water mark; have from < until; have until > current UTC; have duration ≤ `max_allowance_ms`; and have F ≤ cap ≤ M. A PCS SHALL reject a command failing any check and record the reason. No invalid command SHALL relax an existing limit. A profile change or authority-epoch change SHALL use a separately authorised commissioning process while flexible operation is inhibited; a command cannot request an epoch reset.

**FCC-006 — Atomic replacement.** Acceptance SHALL durably commit the sequence high-water mark before flexible use of the command. Acceptance SHALL replace the entire previous allowance; there is no merge, queue or implicit continuation. A command starting in the future removes previous flexible permission immediately; the site uses F until the new interval starts. Issuers SHALL account for this replacement rule. Rejection SHALL leave the previous accepted allowance unchanged, subject to its own expiry and fault rules.

**FCC-007 — Time validity.** At the exact start of a valid interval the allowance becomes eligible; at the exact end it ceases to be eligible. Missing, invalid, expired or not-yet-active permission SHALL NOT imply access to M. The PCS SHALL inhibit flexible use when clock quality is invalid, and SHALL NOT restore superseded permission following a time correction. A restart SHALL preserve the accepted sequence floor but SHALL discard the old allowance and require a fresh command and rearm. If the sequence floor cannot be established, the PCS SHALL inhibit flexible use until a new authorised commissioning process completes.

## 6 Operating behaviour

**FCC-008 — Readiness.** The PCS SHALL monitor and expose the following Boolean decisions: commissioned profile and durable sequence state valid; operator path healthy; clock healthy; PoC measurement healthy; actuator availability sufficient; independent guard ready when required; exclusive control ownership valid; sustainable fallback feasible. Each decision SHALL have a documented source and validity period. A missing, stale or uncertain required decision SHALL be treated as false. Required measurement and operator-path health updates SHALL be within the profile age limits. The PCS SHALL evaluate required readiness and the effective limit at least once within each declared evaluation period, including at the declared schedule boundary within its timing tolerance. Clock and measurement-time accuracy shall be assessed against the declared bounds. A required guard is not made independent merely by running a second process.

**FCC-009 — Startup and arming.** Startup and restart SHALL begin disarmed, with no active allowance. An explicit local authorised rearm SHALL be accepted only if all required readiness decisions are true and a valid, unexpired allowance has been accepted since startup or the last fault. Rearm SHALL NOT by itself enlarge the cap. A rejected rearm SHALL NOT alter the existing armed state. The PCS SHALL implement only the mode/limit combinations in Table 1.

**FCC-010 — Limit selection.** When all readiness decisions are true and the PCS is armed, L SHALL equal the current allowance cap within its validity interval; otherwise L SHALL equal F. If a protective request is required, the logical ceiling remains F but the electrical state is not established by that output. The PCS SHALL prevent an optimisation, supervisory or asset request from increasing L. Internal target SHALL account for the configured margin and declared operating constraints; target is not a proof of compliance.

**FCC-011 — Fault handling.** Loss of any required readiness decision SHALL disarm the PCS and discard the current allowance before it can grant further flexible rights. The PCS SHALL request a separately assessed protective response if configuration/sequence validity, measurement, actuator capability, guard, control ownership or sustainable fallback is unavailable. When only link or clock readiness is false and all fallback prerequisites hold, the PCS SHALL request fallback limiting. Loss detection SHALL satisfy the profile detection budget. The independent physical response SHALL satisfy the full response budget measured from the test-defined fault occurrence, not merely from the controller alarm.

**FCC-012 — Recovery.** Recovery of communication, time synchronisation or another prerequisite SHALL NOT restore a discarded allowance or automatically rearm the system. The PCS SHALL require a fresh valid command and explicit authorised rearm after readiness returns. The high-water mark SHALL survive the fault. The PCS SHALL reject commands while any readiness decision is false. Normal allowance expiry without a fault does not disarm the PCS; later accepted valid allowances can become eligible while it remains armed.

**FCC-013 — Ownership and handover.** The assessed installation SHALL ensure that only the authorised control path can grant or retain flexible operation. Transfer of control, planned maintenance and shutdown SHALL disarm or transfer to a verified bounded enforcement path before releasing authority; the recipient and its effective limit SHALL be verified. Delayed actions from the former owner SHALL NOT increase the accepted limit. The installation SHALL assess common dependencies and actual final-element response.

**Table 1 — Ordered mode selection at each evaluation.** Evaluate top to bottom. A more restrictive protective function remains authoritative regardless of these modes. A fixed F is a logical ceiling even if physical enforcement is unavailable.

| Condition | Mode | L | Armed / allowance |
|---|---|---|---|
| Configuration/sequence, measurement, actuator, guard, ownership or fallback readiness false | PROTECTIVE_REQUESTED | F | False / cleared |
| Otherwise link or clock false | FALLBACK | F | False / cleared |
| All ready; not armed | INHIBITED | F | False / retained only if newly accepted |
| All ready; armed; allowance active | ENFORCING | Allowance cap | True / retained |
| All ready; armed; no active allowance | FALLBACK | F | True / retained until expiry |

6.1 At a single evaluation instant, apply restart first; then readiness and expiry; then command validation and atomic replacement; then authorised rearm; then mode and L selection. A fault at that instant takes precedence over command or rearm. Readiness is evaluated before enabling any physical flexible load. The logical reference model consumes validated readiness decisions and synthetic timestamps; it does not implement a real gateway, watchdog or protective actuator.

## 7 Physical performance and sustainable admission

**FCC-014 — Admission case.** Before enabling flexible operation, the installation SHALL demonstrate a feasible bounded response for the agreed duration and worst assessed conditions, using actual controllable assets, usable energy, power, response and reserves. The fallback case SHALL identify the sustainable end state after finite storage is depleted. Unknown or insufficient capability SHALL inhibit flexible operation. A nameplate power rating or an optimisation prediction alone SHALL NOT count as capability evidence.

**FCC-015 — Measured response.** The PCS and its assessed external functions SHALL achieve the independently established electrical envelope in GP-FCC-02. The full response time includes fault detection, communication, control, actuator movement and settling. The profile SHALL define event reference, detection budget, complete response budget and permitted transition envelope. Each downward limit change SHALL be treated independently; a later downward change SHALL NOT extend an earlier response deadline. An authorised increase may replace only the applicable earlier obligation when the new permission actually becomes valid. If no transition allowance is explicitly accepted (`transition_allowed=false`), none is inferred.

**FCC-016 — Measurement assurance.** The site SHALL provide an independent reference measurement for verification at the PoC. Measurement coverage, sign, CT/VT ratios, uncertainty, time alignment, interval, quality and missing-data handling SHALL be verified. Acknowledgement, requested asset power and calculated battery power SHALL NOT substitute for measured PoC import. The instrument shall not be assumed accurate merely because two software processes agree.

**FCC-017 — Final action.** The installation SHALL verify the complete bounded response, including partial or failed actuation, loss of controller execution or control supply, loss of required measurement, and relevant common dependencies. A protective request or alarm SHALL NOT be treated as achieved electrical compliance. The protective design SHALL respect applicable personnel safety, electrical protection and critical-load requirements. If they cannot be reconciled, the installation is not eligible for this profile.

**FCC-018 — Restoration and service quality.** The PCS SHALL observe the current effective limit during restoration and recharge. The profile SHALL state the permitted restoration rate and separately assessed restoration policy. A commanded increase in the internal power target SHALL NOT exceed the profile maximum recovery ramp; a site with a different required recovery method shall document the approved interaction and remain within this bound. The installation SHALL record usable additional capacity, restriction duration, availability, energy reserve and customer interruptions separately from electrical limit compliance; no minimum useful capacity is implied by an S1 conformance claim.

## 8 Evidence and decisions

**FCC-019 — Event records.** The PCS SHALL retain or export a time-aligned record of profile and configuration identity, received allowance and validation outcome, readiness transitions, effective limit, operating mode, command actions, final feedback, meter samples and data quality. Source and derived data SHALL be distinguishable. Independent test measurements SHALL be kept separately from controller-reported measurements.

**FCC-020 — Coverage and uncertainty.** The assessor SHALL apply the observation rules in GP-FCC-02. Missing, stale, unaligned or uncertain data SHALL NOT establish compliance. An observed violation SHALL remain visible even if other intervals are unverified. Measurement averaging SHALL NOT conceal violations within the observation window defined in the profile.

**FCC-021 — Evidence integrity and availability.** Evidence SHALL be linked to the exact tested implementation, configuration, stimulus, instrument and time base. The assessor SHALL record checksums and custody of exported records. Logging failure SHALL be declared and SHALL NOT disable required enforcement. Loss of required evidence SHALL be handled by the agreed operating policy; a checksum does not establish physical truth.

**FCC-022 — Separate verdicts.** The result record SHALL conform to result.schema.json and distinguish test verdict, observed electrical status, capability, operating mode, and evidence quality. A negative test can pass because a fault was correctly rejected or handled even when observed electrical status is NON_COMPLIANT. No test claim SHALL be based on an unexecuted or blocked test.

## 9 Assessment and lifecycle

**FCC-023 — Claim scope.** The supplier SHALL declare the supported edition and profile, tested hardware/software/configuration, interface, installation boundary, exclusions and evidence. A logical conformance test result is not a physical type assessment, site acceptance or statutory certificate. A claim SHALL identify which level of assessment in GP-FCC-02 has been completed.

**FCC-024 — Changes.** The supplier and site owner SHALL maintain a change classification: A, parameter within an already assessed range with documented validation; B, behavioural/software change needing regression and affected physical tests; C, site or asset/topology change needing installation review and affected commissioning tests; D, assessment-scope change requiring the independent body's decision. Unclassified changes SHALL suspend flexible enable or the affected claim until reviewed. The operator and any certifier retain their own change-approval authority.

**FCC-025 — Operational responsibility.** The connection holder SHALL retain responsibility for the connection and the accepted site operating plan. The supplier SHALL provide documented commissioning, periodic verification, incident reporting, support and configuration-recovery procedures. The applicable operator and independent assessment body SHALL determine their own acceptance and recognition. Site approval is outside the author’s authority.

## 10 Adoption and extension

10.1 Implementations may use other internal representations and interfaces if they reproduce S1 semantics and provide the required evidence. S1 does not specify a wire protocol, a safety integrity level, equipment ratings or a certification mark. The actual telecontrol profile and its security assessment belong to the site approval process. No proprietary GridPass service is required to implement the canonical records.

10.2 A future profile for scheduled multi-interval grants, bidirectional power, multi-PoC constraints or dynamic fallback must define its own schema, semantics and tests. It must not be presented as S1 under an unchanged version.

## 11 Conformance statement

An implementation SHALL state which applicable FCC requirements have been assessed. The conformance statement SHALL list every requirement and its test or inspection result, including exclusions and blockers, and identify the exact profile and assessment boundary. Only a complete applicable assessment can support a claim of conformity to that scope. A public draft, schema validation or a passing reference-oracle suite SHALL NOT be described as a product certificate or permission to connect.

## Informative bibliography

These sources informed the separation of requirements, data models and verification. They are not adopted wholesale, and their copyright remains with their respective owners. No clause-by-clause EN conformity is claimed.

- ENA EREC G100 Issue 2 Amendment 2 (April 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification and https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 project record (draft): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Directive (EU) 2024/1711, amendment inserting Article 6a: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edition 1 (18 November 2026), official public scope (North American reference only): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (structure and drafting): https://www.iso.org/directives-and-policies.html
- RFC 2119 and RFC 8174, requirement-level terminology: https://www.rfc-editor.org/info/rfc2119/ and https://www.rfc-editor.org/info/rfc8174/
