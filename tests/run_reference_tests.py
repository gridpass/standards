#!/usr/bin/env python3
"""Validate schemas and compare the offline oracle with manually specified outcomes."""
import json, hashlib, sys, copy
from pathlib import Path
from reference_model import ROOT, SCHEMAS, V, Model, profile_valid, evaluate_trace, reference_ceiling
from jsonschema import Draft202012Validator
p_path=ROOT/'profiles/LAB-S1-01.json'; p=json.loads(p_path.read_text())
for schema in SCHEMAS.values(): Draft202012Validator.check_schema(schema)
assert profile_valid(p)
assert V['command'].is_valid(json.loads((ROOT/'examples/allowance.json').read_text()))
for change in ({'fallback_w':11000},{'margin_w':6001},{'max_uncertainty_w':201},{'measurement_interval_ms':201},{'detection_budget_ms':1001},{'transition_ceiling_w':5999},{'response_budget_ms':0},{'max_evaluation_period_ms':201},{'max_measurement_age_ms':201},{'max_operator_health_age_ms':201},{'max_clock_error_ms':100},{'max_alignment_error_ms':100}):
    invalid=dict(p,**change); assert not profile_valid(invalid),change
vectors=json.loads((ROOT/'tests/vectors.json').read_text()); reports=[]; failed=0
for group in ('logical','measurement','timeline'):
    for case in vectors[group]:
        errors=[]; outcomes=[]; case_profile_path=ROOT/case.get('profile_file','profiles/LAB-S1-01.json')
        if group=='logical':
            model=Model(p)
            for i,step in enumerate(case['steps']):
                actual=model.step(step); outcomes.append(actual)
                if actual!=step['expected']:errors.append({'step':i,'expected':step['expected'],'actual':actual})
            electrical='NOT_APPLICABLE'; mode=outcomes[-1]['mode']
            capability='UNVERIFIED' # logical readiness does not establish physical capability
        elif group=='measurement':
            actual=evaluate_trace(case,p); outcomes=[actual]; electrical=actual['electrical_status']; mode='NOT_APPLICABLE'; capability='UNVERIFIED'
            if actual!=case['expected']:errors.append({'expected':case['expected'],'actual':actual})
        else:
            test_profile=json.loads(case_profile_path.read_text()); assert profile_valid(test_profile)
            actual=reference_ceiling(case,test_profile); outcomes=[actual]; electrical='NOT_APPLICABLE';mode='NOT_APPLICABLE';capability='UNVERIFIED'
            if actual!=case['expected']:errors.append({'expected':case['expected'],'actual':actual})
        verdict='FAIL' if errors else 'PASS'; failed+=bool(errors)
        report=dict(edition='0.2',trial_id='synthetic-reference-0.2',test_id=case['id'],implementation_id='offline-reference-model-0.2',profile_sha256=hashlib.sha256(case_profile_path.read_bytes()).hexdigest(),level='L1',evidence_type='SIMULATED',test_verdict=verdict,electrical_status=electrical,capability=capability,mode=mode,evidence_quality='INSUFFICIENT' if group=='measurement' and (actual['malformed'] or 'UNVERIFIED' in actual['intervals']) else 'SUFFICIENT',evidence_refs=['tests/vectors.json#'+case['id'],str(case_profile_path.relative_to(ROOT))],notes='Offline synthetic fixture comparison; no physical result.')
        V['result'].validate(report)
        reports.append({'result':report,'outcomes':outcomes,'errors':errors});print(f'{case["id"]}: {verdict}')
print(f'{len(reports)-failed}/{len(reports)} reference scenarios passed; 12 invalid profile cases rejected. Physical tests: NOT RUN.')
if '--write-report' in sys.argv:(ROOT/'examples/reference-run.json').write_text(json.dumps(reports,indent=2)+'\n')
sys.exit(bool(failed))
