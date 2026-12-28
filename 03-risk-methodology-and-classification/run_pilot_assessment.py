"""Nexora synthetic TPRM pilot; no approvals or evidence verification.
Author: Motunrayo Bamiro, CISA (portfolio).
"""
import argparse
import csv
import hashlib
import json
import math
from collections import Counter
from pathlib import Path

import risk_scoring as rs

BASE = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise rs.ValidationError(message)


def index(rows, keys, label):
    result = {}
    for row in rows:
        key = tuple(row[k] for k in keys)
        require(all(key) and key not in result, f'{label}: blank or duplicate key {key}')
        result[key] = row
    return result


def build_pilot(c, inventory, questions, answers, criticality, mappings, controls, supplemental):
    version = str(c['metadata']['configuration_version'])
    services = {r['service_id']: r for r in inventory}
    qids = {q['question_id'] for q in questions}
    control_ids = {f'CTRL-{i:03d}' for i in range(1, 31)}
    require(len(services) == len(inventory) == 25 and len(qids) == len(questions) == 60, 'Unexpected pilot population')
    extra = index(supplemental, ['control_id'], 'supplemental catalog')
    require(set(extra) == {(x,) for x in control_ids if int(x[-3:]) > 24}, 'Supplemental catalog mismatch')
    a = index(answers, ['service_id', 'question_id'], 'IRQ')
    b = index(criticality, ['service_id'], 'criticality')
    m = index(mappings, ['domain_id', 'control_id'], 'mapping')
    e = index(controls, ['service_id', 'control_id'], 'control assessments')
    index(controls, ['control_assessment_id'], 'control assessment IDs')
    require(set(a) == {(s,q) for s in services for q in qids}, 'IRQ population mismatch')
    require(set(b) == {(s,) for s in services}, 'Criticality population mismatch')
    require(set(e) == {(s,k) for s in services for k in control_ids}, 'Control population mismatch')
    require(len(m) == 53 and {k for _,k in m} == control_ids, 'Mapping population mismatch')
    require({d for d,_ in m} == set(c['domain_catalog']), 'Domain coverage mismatch')
    weights = {}
    for (d,k), row in m.items():
        require(row['configuration_version'] == version and row['mapping_status'] == 'proposed', 'Mapping version/status mismatch')
        if (k,) in extra:
            require(extra[(k,)]['domain_id'] == d and float(extra[(k,)]['proposed_domain_weight']) == float(row['control_weight']), 'Supplemental mapping mismatch')
        weights.setdefault(c['domain_catalog'][d]['key'], {})[k] = float(row['control_weight'])
    for w in weights.values():
        rs.check_weights(w, 100)
    qmap = {q['question_id']:q for q in questions}
    results = []
    seen_assessments = set()
    for sid, vendor in sorted(services.items()):
        cr = b[(sid,)]
        aid = cr['assessment_id']
        require(bool(aid) and aid not in seen_assessments, 'Duplicate or missing assessment ID')
        seen_assessments.add(aid)
        require(cr['synthetic'] == 'true' and cr['configuration_version'] == version, f'{sid}: criticality provenance mismatch')
        scores = {}
        for q in sorted(qids):
            row = a[(sid,q)]
            require(row['assessment_id'] == aid and row['synthetic'] == 'true' and row['response_status'] == 'answered', f'{sid}/{q}: invalid IRQ record')
            # IRQ response version refers to the questionnaire version, not the YAML semver.
            require(row['configuration_version'] == qmap[q]['configuration_version'], f'{sid}/{q}: questionnaire version mismatch')
            scores[q] = int(row['response_score'])
            require(1 <= scores[q] <= 5 and row['response_text'] == qmap[q][f'response_{scores[q]}'], f'{sid}/{q}: inconsistent response')
        inherent = rs.calculate_inherent_risk(scores, questions, c)
        crit = rs.calculate_criticality({k:int(cr[k]) for k in c['criticality_model']['factor_weights']}, {k:cr[k] for k in c['criticality_model']['mandatory_criticality']['criteria']}, c)
        tier = rs.determine_vendor_tier(inherent['rating'], crit, c) if crit['complete'] else None
        adjusted = {}
        statuses = Counter()
        pending_na, unassessed = [], []
        for k in sorted(control_ids):
            row = e[(sid,k)]
            require(row['assessment_id'] == aid and row['synthetic'] == 'true' and row['configuration_version'] == version, f'{sid}/{k}: control provenance mismatch')
            expected_catalog = extra[(k,)]['catalog_version'] if (k,) in extra else '1.0'
            require(row['catalog_version'] == expected_catalog, f'{sid}/{k}: catalog version mismatch')
            status = row['control_status']
            statuses[status] += 1
            if status == 'not_applicable':
                require(row['applicability'] == 'not_applicable' and bool(row['assessment_notes']), f'{sid}/{k}: invalid N/A')
                # Unreviewed N/A remains in denominator with zero preliminary credit.
                pending_na.append(k)
                adjusted[k] = 0.0
                continue
            require(row['applicability'] == 'applicable', f'{sid}/{k}: invalid applicability')
            dims = {key:float(row[column]) for key,column in [('design','design_factor'),('implementation','implementation_factor'),('operating_effectiveness','operating_effectiveness_factor')] if row[column] != ''}
            result = rs.calculate_control_effectiveness(dims, row['evidence_confidence'], status, c)
            for field, key in [('raw_effectiveness','raw'),('adjusted_effectiveness','adjusted')]:
                require(math.isclose(float(row[field]), result[key], abs_tol=1e-6), f'{sid}/{k}: stored {field} mismatch')
            require(row['calculation_complete'] == str(result['complete']).lower(), f'{sid}/{k}: calculation status mismatch')
            adjusted[k] = result['adjusted']
            if not result['complete']:
                unassessed.append(k)
        effectiveness = {d:rs.weighted_average({k:adjusted[k] for k in w}, w, 1) for d,w in weights.items()}
        residual = rs.calculate_residual_risk(inherent['domain_scores'], effectiveness, c)
        require(residual['score'] <= inherent['score'] + 1e-9, f'{sid}: residual exceeds inherent')
        # No evidence/approval register yet: all other gates remain pending.
        gates = dict.fromkeys(c['mandatory_control_gates']['gates'], 'pending')
        if vendor['privileged_access'] == 'true' and e[(sid,'CTRL-004')]['control_status'] == 'not_implemented':
            gates['MCG-004'] = 'failed'
        gate_result = rs.evaluate_mandatory_gates(gates, c)
        rating = residual['governed_rating']
        results.append(dict(service_id=sid, assessment_id=aid, vendor_id=vendor['vendor_id'], vendor_name=vendor['vendor_name'], service_name=vendor['service_name'], inherent_score=inherent['score'], inherent_rating=inherent['rating'], criticality_score=crit['score'], criticality_rating=crit['governed_rating'], vendor_tier=tier, expected_vendor_tier=vendor['expected_vendor_tier'], tier_discrepancy=None if tier is None else tier != vendor['expected_vendor_tier'], residual_score=residual['score'], calculated_residual_rating=residual['calculated_rating'], governed_residual_rating=rating, severe_domain_count=residual['severe_domain_count'], risk_floor=residual['risk_floor'], pending_na_controls=pending_na, unassessed_controls=unassessed, control_status_counts=dict(statuses), domain_inherent_scores=inherent['domain_scores'], domain_effectiveness=effectiveness, domain_residual_scores=residual['domain_scores'], escalated_questions=inherent['escalated_questions'], gate_outcomes=gates, blocking_gates=gate_result['blocking_gates'], failed_gates=[k for k,v in gates.items() if v=='failed'], governance_review_complete=False, assessment_status='preliminary', activation_authorized=False, recommended_treatment={'low':'standard_review','medium':'mitigate_or_review_acceptance','high':'prioritize_remediation_and_executive_review','critical':'escalate_for_critical_risk_review'}[rating], configuration_version=version, synthetic=True))
    return results


def run(base=BASE, output_dir=None):
    base = Path(base)
    c = rs.load_config(base/'risk-scoring-config.yaml')
    inventory = rs.load_vendor_inventory(c, base/'vendor-inventory.csv')
    questions = rs.load_questionnaire(c, base/'inherent-risk-questionnaire.csv')
    names = ['synthetic-assessment-responses.csv','synthetic-criticality-responses.csv','control-domain-mapping.csv','synthetic-control-assessments.csv','supplemental-control-catalog.csv']
    rows = build_pilot(c, inventory, questions, *(rs.read_csv(base/n)[1] for n in names))
    provenance = {n:hashlib.sha256((base/n).read_bytes()).hexdigest() for n in ['risk-scoring-config.yaml','vendor-inventory.csv','inherent-risk-questionnaire.csv',*names]}
    summary = dict(relationships=len(rows), inherent_distribution=dict(Counter(r['inherent_rating'] for r in rows)), vendor_tier_distribution=dict(Counter(r['vendor_tier'] or 'pending' for r in rows)), governed_residual_distribution=dict(Counter(r['governed_residual_rating'] for r in rows)), tier_discrepancies=sum(r['tier_discrepancy'] is True for r in rows), pending_na=sum(len(r['pending_na_controls']) for r in rows), unassessed=sum(len(r['unassessed_controls']) for r in rows), activation_authorized=sum(r['activation_authorized'] for r in rows), preliminary=len(rows))
    out = Path(output_dir or base/'pilot-results')
    out.mkdir(parents=True, exist_ok=True)
    (out/'pilot-assessment-results.json').write_text(json.dumps({'summary':summary,'input_sha256':provenance,'assessments':rows}, indent=2, allow_nan=False)+'\n', encoding='utf-8')
    fields = [k for k,v in rows[0].items() if not isinstance(v,(dict,list))] + ['pending_na_count','unassessed_count','failed_gates','blocking_gates']
    with (out/'pilot-vendor-risk-register.csv').open('w',newline='',encoding='utf-8') as f:
        writer = csv.DictWriter(f,fieldnames=fields)
        writer.writeheader()
        for r in rows:
            record = {k:r.get(k) for k in fields}
            record.update(pending_na_count=len(r['pending_na_controls']),unassessed_count=len(r['unassessed_controls']),failed_gates=';'.join(r['failed_gates']),blocking_gates=';'.join(r['blocking_gates']))
            writer.writerow(record)
    print(json.dumps(summary,indent=2))
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=BASE/'pilot-results')
    args = parser.parse_args()
    run(output_dir=args.output_dir)
