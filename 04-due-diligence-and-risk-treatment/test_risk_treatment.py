"""Regression tests for Nexora's synthetic TPRM decision-support engine."""
from datetime import date, datetime, timezone
from pathlib import Path
import pytest
import risk_treatment as rt

AS_OF = date(2026, 12, 31)
BASE = Path(__file__).resolve().parent

@pytest.fixture
def data():
    return {k: rt.read_register(BASE / name, key, rt.REQUIRED[k])
            for k, (name, key) in rt.FILES.items()}

def report(data):
    return rt.validate_registers(data, AS_OF)

def first(data, kind):
    return next(iter(data[kind].values()))

@pytest.mark.parametrize('level,days', [('critical',15),('high',30),('medium',90),('low',180)])
def test_remediation_deadline(level, days):
    assert (rt.remediation_deadline('2026-12-31', level)-AS_OF).days == days

@pytest.mark.parametrize('level,days', [('high',4),('medium',7),('low',14)])
def test_weekday_escalation(level, days):
    due, preliminary = rt.escalation_deadline('2026-12-25T09:00:00+00:00', level)
    assert (due.date()-date(2026,12,25)).days == days
    assert preliminary is True

def test_holiday_calendar():
    due, preliminary = rt.escalation_deadline('2026-12-31T09:00:00+00:00','high',{date(2027,1,1)})
    assert due.date() == date(2027,1,5)
    assert preliminary is False

def test_critical_escalation():
    due, preliminary = rt.escalation_deadline('2026-12-31T12:00:00-06:00','critical')
    assert due == datetime(2027,1,1,18,tzinfo=timezone.utc)
    assert preliminary is False

def test_timezone_required():
    with pytest.raises(ValueError):
        rt.escalation_deadline('2026-12-31T12:00:00','critical')

@pytest.mark.parametrize('current,target,expected', [
    ('IDENTIFIED','UNDER_REVIEW',True),('UNDER_REVIEW','OPEN',True),
    ('UNDER_REVIEW','CLOSED',False),('OPEN','CLOSED',False),
    ('PENDING_VALIDATION','CLOSED',True),('CLOSED','REOPENED',True),
    ('SUPERSEDED','OPEN',False),('UNKNOWN','OPEN',False)])
def test_transitions(current,target,expected):
    assert rt.transition_allowed(current,target) is expected

@pytest.mark.parametrize('due,unresolved,expected', [('2026-12-30',True,True),('2026-12-31',True,False),('2027-01-01',True,False),('',True,False),('2026-12-30',False,False)])
def test_overdue(due,unresolved,expected):
    assert rt.overdue(due,AS_OF,unresolved) is expected

@pytest.mark.parametrize('content', ['id,value\nA,x\nA,y\n','id,value\n,x\n','wrong,value\nA,x\n','id,value\nA\n','id,id\nA,B\n'])
def test_invalid_csv(tmp_path,content):
    p=tmp_path/'bad.csv'; p.write_text(content)
    with pytest.raises(ValueError):
        rt.read_register(p,'id',('value',))

def test_baseline(data):
    r=report(data)
    assert r['record_counts']=={'findings':323,'actions':520,'acceptances':6,'exceptions':6,'evidence':750,'rules':30}
    assert r['integrity_errors']==[]
    assert r['finding_status_counts']=={'UNDER_REVIEW':323}
    assert r['activation_authorized'] is False
    assert r['automatic_approvals'] is False

@pytest.mark.parametrize('kind,field,value,message', [
    ('actions','finding_id','FND-NOT-FOUND','Unknown finding_id'),
    ('actions','vendor_id','VND-NOT-FOUND','Scope mismatch'),
    ('actions','source_evidence_id','EVD-NOT-FOUND','Unknown source_evidence_id'),
    ('acceptances','finding_id','FND-NOT-FOUND','Unknown finding_id'),
    ('exceptions','related_risk_acceptance_id','RA-NOT-FOUND','Unknown related_risk_acceptance_id'),
    ('findings','finding_status','INVALID','Unknown finding status')])
def test_broken_references(data,kind,field,value,message):
    first(data,kind)[field]=value
    assert any(message in e['message'] for e in report(data)['integrity_errors'])

def test_circular_dependency(data):
    a=first(data,'actions'); a['dependency_remediation_id']=a['remediation_id']
    assert any('Circular remediation dependency' in e['message'] for e in report(data)['integrity_errors'])

def test_overdue_action(data):
    a=first(data,'actions'); a['current_due_date']='2026-12-30'
    assert any(x['record_id']==a['remediation_id'] and x['code']=='REMEDIATION_OVERDUE' for x in report(data)['review_alerts'])

def test_missing_escalation_rule(data):
    key=next(k for k,v in data['rules'].items() if v['trigger_type']=='FINDING_IDENTIFIED' and v['severity_scope']=='critical')
    del data['rules'][key]
    assert any('Escalation rule missing' in e['message'] for e in report(data)['integrity_errors'])

@pytest.fixture
def eligible():
    f={'finding_status':'OPEN','issued_date':'2026-12-01','severity':'critical'}
    r={'eligibility_status':'ELIGIBLE','non_waivable_status':'WAIVABLE','blocking_gates':'','compensating_controls':'Synthetic safeguard','security_review_status':'PASSED','erm_review_status':'PASSED','legal_compliance_review_status':'PASSED','independent_review_id':'QA-TEST','residual_risk_rating':'medium','required_approval_authority':rt.AUTHORITY['critical'],'proposed_duration_days':'30','decision_status':'DRAFT'}
    return r,f

def test_eligible_screen_not_approval(eligible):
    r,f=eligible
    assert rt.decision_blockers(r,f,'acceptances',AS_OF)==[]

@pytest.mark.parametrize('field,value,code',[('proposed_duration_days','31','DURATION_OUTSIDE_LIMIT'),('proposed_duration_days','0','DURATION_OUTSIDE_LIMIT'),('proposed_duration_days','','DURATION_NOT_ESTABLISHED'),('required_approval_authority','Authorized Business Management','AUTHORITY_REQUIRES_RECONCILIATION'),('blocking_gates','MCG-004','UNRESOLVED_GATES_REQUIRE_SEPARATE_REVIEW'),('non_waivable_status','NON_WAIVABLE','WAIVER_ELIGIBILITY_NOT_ESTABLISHED'),('eligibility_status','PENDING','ELIGIBILITY_NOT_ESTABLISHED'),('independent_review_id','','INDEPENDENT_REVIEW_NOT_RECORDED'),('security_review_status','PENDING','SECURITY_REVIEW_STATUS_NOT_PASSED')])
def test_acceptance_blockers(eligible,field,value,code):
    r,f=eligible; r[field]=value
    assert code in rt.decision_blockers(r,f,'acceptances',AS_OF)

def test_unissued_finding(eligible):
    r,f=eligible; f['finding_status']='UNDER_REVIEW'; f['issued_date']=''
    assert 'FINDING_NOT_FORMALLY_ISSUED' in rt.decision_blockers(r,f,'acceptances',AS_OF)

def test_expired_acceptance(eligible):
    r,f=eligible; r.update(decision_status='APPROVED',effective_date='2026-12-01',expiration_date='2026-12-31')
    b=rt.decision_blockers(r,f,'acceptances',AS_OF)
    assert 'INVALID_OR_EXPIRED_DECISION_PERIOD' in b
    assert 'HUMAN_AUTHORIZATION_NOT_INDEPENDENTLY_VERIFIED' in b
    assert 'APPROVAL_RECORD_INCOMPLETE' in b

def test_exception_requires_external_verification(eligible):
    r,f=eligible
    assert 'EXCEPTION_AUTHORITY_AND_LIMIT_REQUIRE_EXTERNAL_VERIFICATION' in rt.decision_blockers(r,f,'exceptions',AS_OF)

def test_unsupported_closure():
    b=rt.closure_blockers({},[],{})
    assert {'REQUIRED_ACTIONS_NOT_VALIDATED_AND_CLOSED','FINDING_VALIDATION_NOT_PASSED','SUFFICIENT_SCOPED_EVIDENCE_NOT_ESTABLISHED','SECONDARY_REVIEW_NOT_RECORDED','CLOSURE_DECISION_NOT_RECORDED'} <= set(b)

def test_self_validation():
    f={'validated_by':'OWNER','remediation_owner_id':'OWNER'}
    assert 'INDEPENDENT_VALIDATION_NOT_ESTABLISHED' in rt.closure_blockers(f,[],{})

def test_acceptance_does_not_close_finding(data):
    a=first(data,'acceptances'); a['decision_status']='APPROVED'
    before={k:v['finding_status'] for k,v in data['findings'].items()}
    r=report(data)
    assert before=={k:v['finding_status'] for k,v in data['findings'].items()}
    assert r['activation_authorized'] is False and r['automatic_approvals'] is False
