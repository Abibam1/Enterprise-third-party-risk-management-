"""Nexora Financial Group — simulated TPRM decision-support engine.
Author: Motunrayo Bamiro, CISA. No production authorization is granted.
Run: python risk_treatment.py --as-of 2026-12-31
"""
import argparse
import csv
import json
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
REMEDIATION_DAYS = {'critical': 15, 'high': 30, 'medium': 90, 'low': 180}
ACCEPTANCE_DAYS = {'critical': 30, 'high': 90, 'medium': 180, 'low': 365}
AUTHORITY = {'critical': 'Executive Risk Management Committee',
             'high': 'Designated Executive Risk Owner',
             'medium': 'Authorized Business Management',
             'low': 'Delegated Business Risk Owner'}
TRANSITIONS = {
    'IDENTIFIED': {'UNDER_REVIEW'}, 'UNDER_REVIEW': {'OPEN', 'DISMISSED'},
    'OPEN': {'REMEDIATION_PLANNED', 'IN_REMEDIATION', 'SUPERSEDED'},
    'REMEDIATION_PLANNED': {'IN_REMEDIATION', 'SUPERSEDED'},
    'IN_REMEDIATION': {'PENDING_VALIDATION'},
    'PENDING_VALIDATION': {'CLOSED', 'VALIDATION_FAILED'},
    'VALIDATION_FAILED': {'IN_REMEDIATION'}, 'CLOSED': {'REOPENED'},
    'REOPENED': {'UNDER_REVIEW'}, 'DISMISSED': {'UNDER_REVIEW'},
    'SUPERSEDED': set(),
}
FILES = {
    'findings': ('vendor-findings-register.csv', 'finding_id'),
    'actions': ('remediation-action-register.csv', 'remediation_id'),
    'acceptances': ('risk-acceptance-register.csv', 'risk_acceptance_id'),
    'exceptions': ('exception-register.csv', 'exception_id'),
    'evidence': ('vendor-evidence-register.csv', 'evidence_id'),
    'rules': ('risk-escalation-matrix.csv', 'escalation_rule_id'),
}
SCOPE = ('vendor_id', 'service_id', 'assessment_id', 'control_id')
REQUIRED = {
    'findings': (*SCOPE, 'finding_status', 'severity', 'proposed_severity', 'evidence_id', 'issued_date', 'original_due_date', 'current_due_date', 'identified_at', 'mandatory_gate_id'),
    'actions': (*SCOPE, 'finding_id', 'source_evidence_id', 'dependency_remediation_id', 'remediation_status', 'original_due_date', 'current_due_date'),
    'acceptances': (*SCOPE, 'finding_id', 'evidence_id', 'acceptance_status', 'decision_status', 'blocking_gates', 'non_waivable_status', 'eligibility_status', 'residual_risk_rating', 'maximum_duration_days', 'related_exception_id'),
    'exceptions': (*SCOPE, 'finding_id', 'evidence_id', 'exception_status', 'decision_status', 'blocking_gates', 'non_waivable_status', 'eligibility_status', 'related_risk_acceptance_id', 'related_remediation_ids'),
    'evidence': SCOPE,
    'rules': ('trigger_type', 'severity_scope', 'deadline_value', 'deadline_unit', 'primary_recipient_role'),
}


def read_register(path, key, required=()):
    with path.open(encoding='utf-8-sig', newline='') as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames or []
        if len(fields) != len(set(fields)) or not set((key, *required)) <= set(fields):
            raise ValueError(f'{path.name}: invalid or missing columns')
        records = {}
        for row in reader:
            if None in row or any(v is None for v in row.values()):
                raise ValueError(f'{path.name}: malformed row {reader.line_num}')
            row = {k: v.strip() for k, v in row.items()}
            ident = row[key]
            if not ident or ident in records:
                raise ValueError(f'{path.name}: missing or duplicate ID {ident!r}')
            records[ident] = row
        return records


def remediation_deadline(issued_date, severity):
    return date.fromisoformat(issued_date) + timedelta(days=REMEDIATION_DAYS[severity.lower()])


def escalation_deadline(identified_at, severity, holidays=None):
    """Business days use supplied calendar dates; None means preliminary weekdays."""
    start = datetime.fromisoformat(identified_at.replace('Z', '+00:00'))
    if start.utcoffset() is None:
        raise ValueError('Identification timestamp requires timezone')
    severity = severity.lower()
    if severity == 'critical':
        return start.astimezone(timezone.utc) + timedelta(hours=24), False
    days = {'high': 2, 'medium': 5, 'low': 10}[severity]
    result = start
    while days:
        result += timedelta(days=1)
        if result.weekday() < 5 and result.date() not in (holidays or set()):
            days -= 1
    return result, holidays is None


def transition_allowed(current, target):
    # Structural eligibility only: authorization is a separate control.
    return target in TRANSITIONS.get(current, set())


def overdue(due, as_of, unresolved=True):
    return bool(due and unresolved and date.fromisoformat(due) < as_of)


def split_ids(value):
    return [item.strip() for item in value.split(';') if item.strip()]


def decision_blockers(row, finding, kind, as_of):
    """Conservative screening, not an approval or identity verification service."""
    reasons = []
    if finding.get('finding_status') in {'IDENTIFIED', 'UNDER_REVIEW', 'DISMISSED', 'SUPERSEDED'} or not finding.get('issued_date'):
        reasons.append('FINDING_NOT_FORMALLY_ISSUED')
    if row.get('eligibility_status') != 'ELIGIBLE':
        reasons.append('ELIGIBILITY_NOT_ESTABLISHED')
    if row.get('non_waivable_status') != 'WAIVABLE':
        reasons.append('WAIVER_ELIGIBILITY_NOT_ESTABLISHED')
    if row.get('blocking_gates'):
        reasons.append('UNRESOLVED_GATES_REQUIRE_SEPARATE_REVIEW')
    if not row.get('compensating_controls'):
        reasons.append('COMPENSATING_CONTROLS_NOT_DOCUMENTED')
    for field in ('security_review_status', 'erm_review_status', 'legal_compliance_review_status'):
        if row.get(field) != 'PASSED':
            reasons.append(field.upper() + '_NOT_PASSED')
    if not row.get('independent_review_id'):
        reasons.append('INDEPENDENT_REVIEW_NOT_RECORDED')
    rating = row.get('residual_risk_rating', '').lower()
    severity = finding.get('severity', '').lower()
    if rating not in ACCEPTANCE_DAYS or severity not in ACCEPTANCE_DAYS:
        reasons.append('FINAL_RISK_OR_SEVERITY_UNDETERMINED')
    elif kind == 'acceptances':
        # Conservative provisional routing: stricter of finding and residual risk.
        level = min((rating, severity), key=ACCEPTANCE_DAYS.get)
        if row.get('required_approval_authority') != AUTHORITY[level]:
            reasons.append('AUTHORITY_REQUIRES_RECONCILIATION')
        try:
            duration = int(row.get('proposed_duration_days', ''))
            if not 0 < duration <= ACCEPTANCE_DAYS[level]:
                reasons.append('DURATION_OUTSIDE_LIMIT')
        except ValueError:
            reasons.append('DURATION_NOT_ESTABLISHED')
    if kind == 'exceptions':
        reasons.append('EXCEPTION_AUTHORITY_AND_LIMIT_REQUIRE_EXTERNAL_VERIFICATION')
    if row.get('decision_status') == 'APPROVED' or row.get('acceptance_status') == 'ACTIVE' or row.get('exception_status') == 'ACTIVE':
        try:
            start = date.fromisoformat(row.get('effective_date', ''))
            end = date.fromisoformat(row.get('expiration_date', ''))
            if end <= start or as_of >= end:
                reasons.append('INVALID_OR_EXPIRED_DECISION_PERIOD')
            if kind == 'acceptances' and rating in ACCEPTANCE_DAYS and severity in ACCEPTANCE_DAYS and (end-start).days > min(ACCEPTANCE_DAYS[rating], ACCEPTANCE_DAYS[severity]):
                reasons.append('APPROVED_PERIOD_EXCEEDS_LIMIT')
        except ValueError:
            reasons.append('DECISION_DATES_MISSING_OR_INVALID')
        if not row.get('authorized_by') or not row.get('decision_date'):
            reasons.append('APPROVAL_RECORD_INCOMPLETE')
        reasons.append('HUMAN_AUTHORIZATION_NOT_INDEPENDENTLY_VERIFIED')
    return reasons


def closure_blockers(finding, actions, evidence):
    reasons = []
    if not actions or any(a.get('remediation_status') != 'CLOSED' or a.get('validation_status') != 'PASSED' or not a.get('closure_authorized_by') for a in actions):
        reasons.append('REQUIRED_ACTIONS_NOT_VALIDATED_AND_CLOSED')
    if finding.get('validation_status') != 'PASSED':
        reasons.append('FINDING_VALIDATION_NOT_PASSED')
    ev = evidence.get(finding.get('validation_evidence_id'), {})
    if not ev or ev.get('sufficiency_decision') != 'SUFFICIENT' or any(ev.get(k) != finding.get(k) for k in SCOPE):
        reasons.append('SUFFICIENT_SCOPED_EVIDENCE_NOT_ESTABLISHED')
    reviewer = finding.get('validated_by')
    if not reviewer or reviewer == finding.get('remediation_owner_id') or any(reviewer == a.get('remediation_owner_id') for a in actions):
        reasons.append('INDEPENDENT_VALIDATION_NOT_ESTABLISHED')
    # Require explicit review for all prototype closure scenarios (conservative).
    if not finding.get('secondary_review_id'):
        reasons.append('SECONDARY_REVIEW_NOT_RECORDED')
    if not finding.get('closed_by') or not finding.get('closed_at'):
        reasons.append('CLOSURE_DECISION_NOT_RECORDED')
    return reasons + ['HUMAN_CLOSURE_AUTHORITY_REQUIRES_EXTERNAL_VERIFICATION']


def validate_registers(data, as_of):
    errors, alerts = [], []
    def error(ident, message):
        errors.append({'record_id': ident, 'message': message})
    def alert(ident, code, **details):
        alerts.append({'record_id': ident, 'code': code, **details})
    findings, actions, evidence = (data[k] for k in ('findings', 'actions', 'evidence'))
    rules = {r['severity_scope']: r for r in data['rules'].values() if r['trigger_type'] == 'FINDING_IDENTIFIED'}
    for level, days in {'critical': 24, 'high': 2, 'medium': 5, 'low': 10}.items():
        r = rules.get(level, {})
        if r.get('deadline_value') != str(days):
            error(level, 'Escalation rule missing or inconsistent with policy')
    def reference(ident, row, field, target, required=False, scope=SCOPE):
        value = row.get(field, '')
        if not value:
            if required:
                error(ident, f'Missing {field}')
            return
        other = target.get(value)
        if other is None:
            error(ident, f'Unknown {field}: {value}')
        elif any(row.get(k) and row.get(k) != other.get(k) for k in scope):
            error(ident, f'Scope mismatch for {field}: {value}')
    for ident, f in findings.items():
        reference(ident, f, 'evidence_id', evidence, bool(f.get('control_id')))
        reference(ident, f, 'risk_acceptance_id', data['acceptances'])
        reference(ident, f, 'exception_id', data['exceptions'])
        status = f['finding_status']
        if status not in TRANSITIONS:
            error(ident, 'Unknown finding status')
        if status in {'IDENTIFIED', 'UNDER_REVIEW'} and f.get('proposed_severity') == 'critical':
            alert(ident, 'IMMEDIATE_CRITICAL_CANDIDATE_REVIEW', gate=f['mandatory_gate_id'])
        if status not in {'IDENTIFIED', 'UNDER_REVIEW', 'DISMISSED'}:
            try:
                expected = remediation_deadline(f['issued_date'], f['severity'])
                if f['original_due_date'] != expected.isoformat():
                    error(ident, 'Original remediation deadline does not match policy')
                if not f['current_due_date']:
                    error(ident, 'Current remediation deadline missing')
                if f['current_due_date'] != f['original_due_date']:
                    alert(ident, 'DEADLINE_CHANGE_REQUIRES_AUTHORIZED_HISTORY')
                if overdue(f['current_due_date'], as_of, status not in {'CLOSED', 'SUPERSEDED'}):
                    alert(ident, 'FINDING_OVERDUE')
                deadline, preliminary = escalation_deadline(f['identified_at'], f['severity'])
                alert(ident, 'ESCALATION_DEADLINE_REVIEW', deadline=deadline.isoformat(), preliminary=preliminary, recipient=rules.get(f['severity'].lower(), {}).get('primary_recipient_role'))
            except (ValueError, KeyError):
                error(ident, 'Invalid or missing issued finding dates/severity')
            if not f.get('risk_owner_id') or not f.get('remediation_owner_id'):
                error(ident, 'Issued finding missing ownership')
        if status == 'CLOSED':
            for reason in closure_blockers(f, [a for a in actions.values() if a['finding_id'] == ident], evidence):
                alert(ident, reason)
    for ident, a in actions.items():
        reference(ident, a, 'finding_id', findings, True)
        reference(ident, a, 'source_evidence_id', evidence, bool(a.get('control_id')))
        reference(ident, a, 'dependency_remediation_id', actions, scope=(*SCOPE, 'finding_id'))
        visited = {ident}
        next_id = a['dependency_remediation_id']
        while next_id in actions:
            if next_id in visited:
                error(ident, 'Circular remediation dependency')
                break
            visited.add(next_id)
            next_id = actions[next_id]['dependency_remediation_id']
        try:
            if overdue(a['current_due_date'], as_of, a['remediation_status'] != 'CLOSED'):
                alert(ident, 'REMEDIATION_OVERDUE')
        except ValueError:
            error(ident, 'Invalid remediation deadline')
    for kind in ('acceptances', 'exceptions'):
        for ident, row in data[kind].items():
            reference(ident, row, 'finding_id', findings, True)
            reference(ident, row, 'evidence_id', evidence, bool(row.get('control_id')))
            if kind == 'acceptances':
                reference(ident, row, 'related_exception_id', data['exceptions'], scope=(*SCOPE, 'finding_id'))
            else:
                reference(ident, row, 'related_risk_acceptance_id', data['acceptances'], scope=(*SCOPE, 'finding_id'))
                for rem in split_ids(row['related_remediation_ids']):
                    reference(ident, {**row, 'rem': rem}, 'rem', actions, True, (*SCOPE, 'finding_id'))
            alert(ident, 'DECISION_REVIEW_REQUIRED', blockers=decision_blockers(row, findings.get(row['finding_id'], {}), kind, as_of))
    return {'as_of': as_of.isoformat(), 'synthetic': True,
            'record_counts': {k: len(v) for k, v in data.items()},
            'finding_status_counts': dict(Counter(f['finding_status'] for f in findings.values())),
            'integrity_errors': errors, 'review_alerts': alerts,
            'activation_authorized': False, 'automatic_approvals': False,
            'limitations': ['No approval identity verification or mutation of records.', 'Business-day deadlines preliminary without approved holiday calendar.', 'Selected escalation triggers only; remaining matrix rules require implementation.', 'No production authorization or evidence authenticity verification.']}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data-dir', type=Path, default=BASE)
    parser.add_argument('--as-of', required=True, type=date.fromisoformat)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    try:
        data = {k: read_register(args.data_dir / filename, key, REQUIRED[k]) for k, (filename, key) in FILES.items()}
        report = validate_registers(data, args.as_of)
    except (OSError, ValueError) as exc:
        print(json.dumps({'integrity_errors': [str(exc)], 'activation_authorized': False}))
        return 1
    result = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(result + '\n', encoding='utf-8')
    print(result)
    return int(bool(report['integrity_errors']))


if __name__ == '__main__':
    raise SystemExit(main())
