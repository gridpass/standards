"""Offline logical and observation oracle. NOT a controller; no I/O except local test data."""
import json
from pathlib import Path
from jsonschema import Draft202012Validator
ROOT=Path(__file__).resolve().parents[1]
SCHEMAS={n:json.loads((ROOT/'schemas'/f'{n}.schema.json').read_text()) for n in ('profile','command','result')}
V={n:Draft202012Validator(s) for n,s in SCHEMAS.items()}
READY=('commissioned','link','clock','meter','actuator','guard','owner','fallback_ready')
CRITICAL=('commissioned','meter','actuator','guard','owner','fallback_ready')
BASE=1800000000000

def profile_valid(p):
    if not V['profile'].is_valid(p): return False
    return (p['fallback_w'] <= p['max_import_w'] and
            p['max_uncertainty_w'] <= p['margin_w'] <= p['fallback_w'] and
            p['measurement_interval_ms'] <= p['detection_budget_ms'] <= p['response_budget_ms'] and
            p['max_evaluation_period_ms'] <= p['detection_budget_ms'] and
            p['max_measurement_age_ms'] <= p['detection_budget_ms'] and
            p['max_operator_health_age_ms'] <= p['detection_budget_ms'] and
            p['max_clock_error_ms'] < p['measurement_interval_ms'] and
            p['max_alignment_error_ms'] < p['measurement_interval_ms'] and
            p['fallback_w'] <= p['transition_ceiling_w'] <= p['max_import_w'])

class Model:
    def __init__(self, p):
        if not profile_valid(p) or p['profile_type'] != 'LAB': raise ValueError('only valid LAB profiles')
        self.p=p; self.high=0; self.allowance=None; self.armed=False
        self.ready={k:True for k in READY}; self.last=-1
    def step(self, step):
        t=step['t_ms']
        if type(t) is not int or t<0 or t<self.last: raise ValueError('non-monotonic test time')
        self.last=t; now=BASE+t; p=self.p
        if step.get('restart',False): self.armed=False; self.allowance=None
        updates=step.get('ready',{})
        if any(k not in READY or type(v) is not bool for k,v in updates.items()): raise ValueError('invalid fixture readiness')
        self.ready.update(updates)
        healthy=all(self.ready.values())
        if not healthy: self.armed=False; self.allowance=None
        elif self.allowance and now>=self.allowance['until_utc_ms']: self.allowance=None
        verdict='NONE'
        if 'cmd' in step:
            c=step['cmd']; verdict='REJECT'
            if healthy and step.get('origin_valid') is True and V['command'].is_valid(c):
                if (all(c[k]==p[k] for k in ('connection_id','authority_id','epoch')) and
                    c['sequence']>self.high and c['from_utc_ms']<c['until_utc_ms'] and c['until_utc_ms']>now and
                    c['until_utc_ms']-c['from_utc_ms']<=p['max_allowance_ms'] and
                    p['fallback_w']<=c['cap_w']<=p['max_import_w']):
                    # Logical atomic assignment models a successful durable commit; persistence is not tested here.
                    self.high=c['sequence']; self.allowance=c.copy(); verdict='ACCEPT'
        rearm='NONE'
        if 'rearm' in step:
            if healthy and self.allowance is not None and step['rearm'] is True:
                self.armed=True; rearm='ACCEPT'
            else: rearm='REJECT' # rejected requests never change an already armed state
        cap=p['fallback_w']; mode='FALLBACK'
        if not all(self.ready[k] for k in CRITICAL): mode='PROTECTIVE_REQUESTED'
        elif not healthy: mode='FALLBACK'
        elif not self.armed: mode='INHIBITED'
        elif self.allowance and self.allowance['from_utc_ms']<=now<self.allowance['until_utc_ms']:
            mode='ENFORCING'; cap=self.allowance['cap_w']
        return {'mode':mode,'cap_w':cap,'armed':self.armed,'sequence_floor':self.high,'command':verdict,'rearm':rearm}

def observe(sample,cap,p):
    if sample is None or sample.get('quality')!='VALID': return 'UNVERIFIED'
    v,u=sample.get('power_w'),sample.get('uncertainty_w')
    if type(v) is not int or type(u) is not int or not 0<=u<=p['max_uncertainty_w']: return 'UNVERIFIED'
    if v+u<=cap:return 'COMPLIANT'
    if v-u>cap:return 'NON_COMPLIANT'
    return 'UNVERIFIED'

def evaluate_trace(case,p):
    dt=p['measurement_interval_ms']; start,end=case['start_ms'],case['end_ms']
    if type(start) is not int or type(end) is not int or end<=start or (end-start)%dt: raise ValueError('invalid observation window')
    samples={}; malformed=False
    for s in case['samples']:
        t=s.get('start_ms')
        if type(t) is not int or t<start or t>=end or (t-start)%dt or s.get('end_ms')!=t+dt:
            malformed=True; continue
        if t in samples: malformed=True; samples[t]=None; continue
        samples[t]=s
    slots=list(range(start,end,dt)); caps=case['ceilings_w']
    if len(caps)!=len(slots) or any(type(c) is not int or c<0 for c in caps): raise ValueError('invalid independent ceiling fixture')
    decisions=[observe(samples.get(t),c,p) for t,c in zip(slots,caps)]
    overall=('NON_COMPLIANT' if 'NON_COMPLIANT' in decisions else 'UNVERIFIED' if malformed or 'UNVERIFIED' in decisions else 'COMPLIANT')
    return {'intervals':decisions,'electrical_status':overall,'malformed':malformed}


def reference_ceiling(case,p):
    """Independent, synthetic authorised effective limit timeline; never use DUT output."""
    t0,end=case['start_ms'],case['end_ms'];dt=p['measurement_interval_ms']
    prev=case['initial_w']; obligations=[]; events=case['changes']; i=0; values=[]
    if end<=t0 or (end-t0)%dt or not p['fallback_w']<=prev<=p['max_import_w']: raise ValueError('bad timeline')
    if any((e['t_ms']-t0)%dt or not t0<=e['t_ms']<end or not p['fallback_w']<=e['limit_w']<=p['max_import_w'] for e in events): raise ValueError('bad timeline change')
    if any(a['t_ms']>=b['t_ms'] for a,b in zip(events,events[1:])):raise ValueError('unordered or concurrent effective changes')
    for t in range(t0,end,dt):
        if i<len(events) and events[i]['t_ms']==t:
            new=events[i]['limit_w']
            if new<prev:
                obligations.append((t+p['response_budget_ms'] if p['transition_allowed'] else t,min(prev,p['transition_ceiling_w']),new))
            elif new>prev:
                # Fixtures contain only independent, valid, effective authorisations.
                obligations=[]
            prev=new;i+=1
        values.append(min(old if t<deadline else new for deadline,old,new in obligations) if obligations else prev)
    return values
