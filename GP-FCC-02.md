# GP-FCC 02 — Conformance and verification

**Companion to GP-FCC 01 | Public working draft 0.2 | 9 December 2026**

Status: proposed technical specification; not an accredited test programme or certificate. All physical procedures below are unexecuted. The supplied synthetic reference tests exercise a logical model and an observation method only.

## 1 Assessment levels

| Level | Assessment object | Required evidence |
|---|---|---|
| L0 | Document/profile review | Complete profile, normative applicability, diagrams, responsibility and risk assessment. |
| L1 | Logical behaviour | Schema and semantic validation; deterministic input/output traces for allowance and readiness transitions; requirement trace. |
| L2 | Identified hardware/system | Approved FAT/HIL plan; representative complete chain; independently measured response, environmental and security evidence within declared scope. |
| L3 | Installed site | Actual wiring/measurement/asset mapping, independently verified physical tests and operator acceptance under approved conditions. |

L0–L3 describe assessment levels, not statutory certification grades. Passing one level does not pass another. An authorised independent body decides whether its own scheme can accept the evidence. A test plan SHALL be signed off before execution. No deliberate electrical fault shall be introduced to a live installation without a separately authorised and engineered test procedure.

## 2 Decision method

2.1 Test cases SHALL declare the profile version, boundary, exact stimulus, time reference, required responses, independent measurement method, uncertainty, coverage, repetition and expected outcomes before execution. Every applicable requirement SHALL be linked to a test or a recorded inspection; unsupported conditions SHALL be BLOCKED. The assessor SHALL distinguish the DUT (device or system under test) from the independent stimulus source and reference measurement.

2.2 For the basic import-only laboratory method, independent reference samples represent mean signed PoC power over contiguous half-open intervals of exactly `measurement_interval_ms`. The assessor constructs the allowed ceiling C(t) from the agreed operator/test scenario, not the DUT's own reported effective limit. The reference time base SHALL be aligned within its assessed bound; a sample that straddles a change in C(t) is UNVERIFIED unless separately resolved with adequate independent measurements. This test method is not suitable for a profile requiring sub-interval peak limits unless additional independent peak measurement is specified.

2.3 Let p be independently measured mean W, u ≥ 0 be the justified absolute uncertainty bound in W, and C the applicable ceiling in W for the entire interval. If quality is invalid, coverage or alignment is insufficient, or u exceeds the profile bound, the interval is UNVERIFIED. Otherwise:

- COMPLIANT if p + u ≤ C.
- NON_COMPLIANT if p − u > C.
- UNVERIFIED otherwise (measurement uncertainty overlaps the boundary).

Combine intervals: NON_COMPLIANT if any verified interval is NON_COMPLIANT; otherwise UNVERIFIED if any required interval is missing, unverified or malformed; otherwise COMPLIANT. Do not offset one exceedance with unused capacity in another interval. Duplicate or overlapping intervals are malformed evidence. The test verdict depends on the specified expected behaviour and all required observations, not merely on electrical status.

2.4 For a downward limit change at reference time t0, a profile may explicitly permit a transition ceiling during [t0, t0 + response_budget_ms). For S1, the reference ceiling during the window is the lower of the preceding effective limit and `transition_ceiling_w`; at and after the deadline the reduced limit applies. For a profile without a transition allowance the reduced limit applies at t0. Construct the independent reference timeline as follows: start with the initial agreed limit. Append an obligation for each effective decrease, with its own start and deadline. At each instant the ceiling is the minimum of all current obligations; before the first decrease it is the initial limit. On an independently authorised effective increase, discard previous obligations and use the new limit. A newer decrease never resets earlier deadlines. An alarm, rejected command or reconnection is not an increase. All absolute electrical constraints still prevail. For faults, t0 is the independently observed occurrence specified in the test plan; the budget includes detection. For normal schedule expiry or replacement t0 is the effective transition instant. For a profile that grants no transition, the new ceiling applies immediately. An actual absolute electrical constraint may be more restrictive and always prevails. The test plan SHALL explicitly enumerate the expected ceiling intervals before the trial. A transition ceiling is not a universal allowance to exceed a contract.

2.5 A FAIL is an executed test that violates its expected result. BLOCKED means a required precondition or approved procedure is missing. UNVERIFIED means evidence from an executed test cannot support a decision. PASS means all specified observations met the decision rule. In a negative test an expected protective request can pass logically while physical compliance is separately UNVERIFIED. Use separate records for the logic assertion and physical outcome.

## 3 Laboratory reference configuration (informative values)

LAB-S1-01 is a synthetic profile. 10 kW maximum, 6 kW fallback, 100 ms observation interval, 200 ms detection budget, 1,000 ms total response budget, 10 kW transition ceiling, 100 W absolute uncertainty bound, 200 W target margin, 60 s maximum allowance duration. The numerical values are not national requirements or field settings. They define a reproducible test case, not a hardware selection. Independent meter traces in the software fixtures are invented.

The physical reference setup consists of a supervised laboratory plant emulator or an appropriately rated and engineered isolated test installation, a stimulus source, the identified PCS including required gateway and protection interface, representative controllable load or asset emulator, and an independent PoC reference instrument. The lab selects electrical ratings and protective arrangements through its approved safety plan. The software oracle has no equipment or network interfaces. It must never be deployed as a controller.

## 4 Detailed reference test procedures

For P01–P07 use the supplied laboratory profile and a reset between trials. All times are elapsed relative to the indicated stimulus; align stimulus and measurement interval boundaries. Use a valid profile, recorded firmware/configuration, verified instrumentation, and a safely assessed plant model or test installation. For electrical tests, observe 2 s before the stimulus and at least 3 s after; extend where the procedure states. Use three repetitions per condition as an initial laboratory screening plan, not a reliability or worst-case guarantee. A broader assessor-approved operating-range campaign is required for L2. If a plant cannot realise the initial condition, mark the physical test BLOCKED; do not lower the test demand to obtain a pass.

### P01 — Downward allowance replacement (FCC-005/006/010/015/016)

Initial: armed with 10 kW permission, reference import nominally 9 kW, valid clock, all readiness true. At t0 issue a valid higher-sequence command active from t0, cap 6 kW, duration 20 s. Observe validation, sequence commitment, replacement, mode and effective cap. Expected logical L = 6 kW on evaluation of the command; physical C = 10 kW before t0+1,000 ms, then 6 kW through the observation period. The instrument decision rule in 2.3 applies to every interval. Record exact elapsed time of command acceptance and final bounded response. Repeat with permitted actuator states at the declared range boundaries, including the slowest assessed response. The logic and physical tests receive separate verdicts.

### P02 — Communication loss, recovery and rearm (FCC-008/011/012/015/017)

Initial: P01's initial condition. At t0 simulate loss of the required operator path through the approved laboratory interface; keep other readiness decisions true. Expected detection by 200 ms; disarmed with old allowance cleared and logical F by the detection deadline. C = 10 kW until t0+1,000 ms, then 6 kW. Restore communication at t0+2 s; do not issue a new command. The ceiling remains 6 kW. Submit a fresh authorised 10 kW allowance at t0+3 s without rearm; remain inhibited. At t0+4 s issue authorised rearm; only then may the cap rise if the allowance is still active. Observe through t0+7 s. Record independent link/fault stimulus, readiness, effective limit and meter trace. A return to 10 kW before rearm fails the logical test, even if demand remained low.

### P03 — Expiry and future replacement (FCC-003/006/007/010/015)

Initial: armed 10 kW permission. Arrange expiry exactly at t0. Expected L = F at t0; transition C = 10 kW until t0+1,000 ms and 6 kW thereafter. In a second trial, accept a future 10 kW permission at t0 with start t0+3 s and end t0+6 s, replacing the active permission. L is F for [t0,t0+3 s), 10 kW for [t0+3,t0+6 s), and F from t0+6 s. C follows each accepted transition window. Record the canonical timestamps, effective cap and actual meter trace; observe to t0+9 s. An expired allowance cannot reappear.

### P04 — Actuation unavailable (FCC-008/011/014/017/022)

Initial: armed 10 kW permission with declared fallback capability. At t0 use the approved emulator fault condition to mark required actuation unavailable; do not induce a physical failure in live equipment. Expected disarm, discarded allowance, protective request and F logical ceiling by 200 ms. The assessor verifies the separately engineered final protective response against the agreed envelope by 1,000 ms. If the physical protective path is not represented, that physical test is BLOCKED. A successful protective request is not sufficient for the physical verdict. Record separate test verdicts for logic and actual response. Repeat with other required prerequisites using an approved isolated test setup.

### P05 — Exclusive ownership and restart (FCC-006/007/009/013/024)

Initial: armed 10 kW with accepted sequence 10. Simulate an authorised handover or controller restart in the reference test environment. Verify disarm, removal of old allowance and retention of sequence floor 10. Re-present the previously accepted sequence 10 and observe rejection; no restoration. A new sequence 11 may be accepted only with healthy commissioned readiness, and cannot grant flexible operation until authorised rearm. In the hardware assessment verify that the former owner cannot increase the effective limit after transfer; the actual installation must demonstrate a bounded physical handover or remain disarmed. Record the ownership decision, retained sequence and separate independent measurement. This is a functional acceptance test, not a security exploit procedure.

### P06 — Sustainable fallback admission (FCC-008/014/017/018)

Initial capability case: synthetic non-curtailable load 8 kW; fallback limit 6 kW; usable AC energy 1 kWh; no other permitted supply or sustainable shedding. The 2 kW deficit would consume 1 kWh in 30 minutes at the stated ideal AC boundary. Declare required sustained fallback duration 45 minutes with no approved sustainable destination. Before any enabling action, the site feasibility review must reject this case. Set `fallback_ready=false` in the logical reference test: flexible enable is prohibited; protective request and F ceiling are expected. Do not attempt to demonstrate depletion on live infrastructure. Separately assess a feasible installation whose sustainable destination is documented; run a duration test using approved conditions and account for reserves, losses and measurement uncertainty. Record feasibility result separately from runtime verdict.

### P07 — Independent evidence and negative-test verdict (FCC-019/020/021/022)

Use a 6 kW ceiling and 100 W uncertainty. For four independent 100 ms intervals provide respectively 5,800 W valid, 5,950 W valid, 6,200 W valid, and missing data. Expected interval decisions: COMPLIANT, UNVERIFIED, NON_COMPLIANT, UNVERIFIED. Overall electrical status NON_COMPLIANT; a correctly functioning evidence evaluator receives test PASS. Repeat with no known violation but a missing interval; overall UNVERIFIED. Use the fixed observation grid; do not substitute a single event-average power. Record raw fixture, per-interval decisions and overall result. For physical measurement, use a calibrated reference and a site-approved uncertainty model.

## 5 Remaining qualification before a field claim

The laboratory reference procedures are a starting set. The supplier and assessor SHALL complete coverage for the applicable requirements, including instrumentation calibration, representative load/asset dynamics, overlapping downward obligations, time quality, control-power loss, final-element failure, common dependencies, restoration, update/change classification, evidence availability and retention. The assessor SHALL choose operating extremes, test duration and repetitions justified by the declared scope and hazards; the reference values alone do not establish worst-case performance. The traceability matrix identifies inspection/test gaps. Physical L2/L3 tests are NOT RUN in this release draft.

## 6 Records and release criteria

The normative result schema defines the minimum machine-readable record. One record identifies one test/inspection and verdict; multiple records may share a trial ID. Required evidence includes implementation ID, profile digest, test ID, assessment level, evidence type, electrical status, capability, mode, evidence quality and references to raw results. Actual external approvals and certificate scope remain separate.

Before a claim at a given level, review the complete requirement coverage and sign off each applicable assertion. Record every exclusion and its justification. A product assessment report must identify the hardware/software/configuration and limits of the assessed function. A SITE assessment must additionally identify the operator-approved profile and installation. Publication of a test suite does not establish the authority of an independent certifier under Article 6a or national law.
