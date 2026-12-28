"""Nexora TPRM calculation prototype (synthetic portfolio only).
Author: Motunrayo Bamiro, CISA
No risk acceptance, exception approval or activation authorization is performed.
"""
import csv
import json
import math
import re
from collections import Counter
from datetime import date
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parent


class ValidationError(ValueError):
    """Invalid or incomplete assessment input."""


class UniqueLoader(yaml.SafeLoader):
    pass


def _unique_mapping(loader, node):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node)
        if key in result:
            raise ValidationError(f"Duplicate YAML key: {key}")
        result[key] = loader.construct_object(value_node)
    return result


UniqueLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _unique_mapping
)


def number(value, minimum, maximum):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValidationError(f"Expected numeric value: {value!r}")
    if not math.isfinite(value) or not minimum <= value <= maximum:
        raise ValidationError(f"Value outside {minimum}..{maximum}: {value}")
    return float(value)


def check_weights(weights, total):
    if not weights:
        raise ValidationError("No applicable weights")
    for value in weights.values():
        if number(value, 0, total) <= 0:
            raise ValidationError("Weights must be positive")
    if not math.isclose(sum(weights.values()), total, abs_tol=1e-9):
        raise ValidationError(f"Weights must total {total}")


def validate_config(c):
    check_weights(c['domain_weights'], 100)
    check_weights(c['criticality_model']['factor_weights'], 100)
    check_weights(c['control_effectiveness']['dimension_weights'], 1)
    if len(c['domain_weights']) != c['inherent_risk']['expected_domain_count']:
        raise ValidationError('Incorrect domain count')
    if {v['key'] for v in c['domain_catalog'].values()} != set(c['domain_weights']):
        raise ValidationError('Domain catalog mismatch')
    if len(c['domain_catalog']) != len(c['domain_weights']):
        raise ValidationError('Duplicate domain mapping')
    order = c['risk_rating_order']
    if order != {'low': 1, 'medium': 2, 'high': 3, 'critical': 4}:
        raise ValidationError('Invalid rating order')
    thresholds = c['risk_thresholds']
    if set(thresholds) != set(order):
        raise ValidationError('Missing or unexpected thresholds')
    values = [number(thresholds[k], 0, 100) for k in sorted(order, key=order.get)]
    if values[0] != 0 or any(a >= b for a, b in zip(values, values[1:])):
        raise ValidationError('Thresholds must start at zero and increase')
    for group in (c['control_effectiveness']['rating_factors'], c['evidence_confidence']['factors']):
        for value in group.values():
            number(value, 0, 1)
    number(c['residual_risk']['maximum_mitigation_factor'], 0, 1)
    if len(c['mandatory_control_gates']['gates']) != c['mandatory_control_gates']['expected_gate_count']:
        raise ValidationError('Incorrect gate count')
    for key in ('configuration_version', 'methodology_version', 'schema_version'):
        if not c['metadata'].get(key):
            raise ValidationError(f'Missing {key}')
    return c


def load_config(path=BASE / 'risk-scoring-config.yaml'):
    with open(path, encoding='utf-8') as f:
        return validate_config(yaml.load(f, Loader=UniqueLoader))


def read_csv(path):
    with open(path, newline='', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames):
            raise ValidationError('Missing or duplicate CSV headers')
        rows = list(reader)
        if any(None in row or None in row.values() for row in rows):
            raise ValidationError('Incorrect CSV row width')
        return reader.fieldnames, rows


def load_vendor_inventory(c, path=None):
    spec = c['inventory']
    headers, rows = read_csv(path or BASE / spec['source_file'])
    if set(headers) != set(spec['required_columns']) or len(headers) != spec['expected_column_count']:
        raise ValidationError('Inventory schema mismatch')
    services, vendors, units = set(), {}, {}
    for row in rows:
        sid = row['service_id']
        if sid in services:
            raise ValidationError(f'Duplicate service: {sid}')
        services.add(sid)
        for key in headers:
            if key not in spec['nullable_columns'] and not row[key].strip():
                raise ValidationError(f'{sid}: missing {key}')
        for key, pattern in spec['identifier_patterns'].items():
            if key in row and not re.fullmatch(pattern, row[key]):
                raise ValidationError(f'{sid}: invalid {key}')
        for key in spec['boolean_columns']:
            if row[key] not in spec['allowed_csv_boolean_values']:
                raise ValidationError(f'{sid}: invalid Boolean {key}')
        for key, allowed in [('vendor_category', spec['vendor_categories']), ('relationship_status', spec['relationship_statuses']), ('data_classification', spec['data_classifications']), ('expected_vendor_tier', c['risk_rating_order'])]:
            if row[key] not in allowed:
                raise ValidationError(f'{sid}: invalid {key}')
        for key in ('registration_date', 'engagement_date'):
            if row[key]:
                try:
                    parsed = date.fromisoformat(row[key])
                    if parsed.isoformat() != row[key]:
                        raise ValueError('Noncanonical date')
                except ValueError as exc:
                    raise ValidationError(f'{sid}: invalid {key}') from exc
        if row['relationship_status'] == 'active' and not row['engagement_date']:
            raise ValidationError(f'{sid}: active relationship missing engagement date')
        if row['data_access'] == 'false' and any(row[k] == 'true' for k in ('personal_data_access', 'restricted_data_access')):
            raise ValidationError(f'{sid}: inconsistent data access')
        vid, uid = row['vendor_id'], row['business_unit_id']
        master = (row['vendor_name'], row['vendor_category'])
        if vendors.setdefault(vid, master) != master:
            raise ValidationError(f'{vid}: conflicting vendor master')
        if units.setdefault(uid, row['business_unit_name']) != row['business_unit_name']:
            raise ValidationError(f'{uid}: conflicting business unit')
    return rows


def load_questionnaire(c, path=None):
    spec = c['inherent_risk']['questionnaire']
    _, rows = read_csv(path or BASE / spec['source_file'])
    groups, ids = {}, set()
    if len(rows) != spec['expected_question_count']:
        raise ValidationError('Incorrect questionnaire count')
    for row in rows:
        qid, domain = row['question_id'], row['domain_id']
        if not qid or qid in ids or domain not in c['domain_catalog']:
            raise ValidationError(f'Invalid question identifier or domain: {qid}')
        ids.add(qid)
        options = [row[f'response_{i}'].strip() for i in range(1, 6)]
        if not all(options) or len(set(options)) != 5:
            raise ValidationError(f'{qid}: invalid response options')
        weight = float(row['question_weight'])
        groups.setdefault(domain, {})[qid] = weight
    if set(groups) != set(c['domain_catalog']):
        raise ValidationError('Missing questionnaire domain')
    for weights in groups.values():
        if len(weights) != spec['expected_questions_per_domain']:
            raise ValidationError('Incorrect domain question count')
        check_weights(weights, spec['required_question_weight_per_domain'])
    return rows


def weighted_average(values, weights, maximum):
    if not values or set(values) != set(weights):
        raise ValidationError('Missing or unexpected weighted inputs')
    for w in weights.values():
        if number(w, 0, 100) <= 0:
            raise ValidationError('Nonpositive weight')
    return math.fsum(number(v, 0, maximum) * weights[k] for k, v in values.items()) / math.fsum(weights.values())


def normalize_score(score):
    return (number(score, 1, 5) - 1) * 25


def classify_risk(score, c):
    score = number(score, 0, 100)
    return max((k for k, v in c['risk_thresholds'].items() if score >= v), key=c['risk_rating_order'].get)


def calculate_inherent_risk(answers, questionnaire, c):
    # Initial prototype requires all questions; no automatic N/A exclusions.
    if set(answers) != {q['question_id'] for q in questionnaire}:
        raise ValidationError('Incomplete or unexpected questionnaire responses')
    groups, weights, escalations = {}, {}, []
    for q in questionnaire:
        qid = q['question_id']
        score = number(answers[qid], 1, 5)
        if not score.is_integer():
            raise ValidationError(f'{qid}: response must be an integer')
        key = c['domain_catalog'][q['domain_id']]['key']
        groups.setdefault(key, {})[qid] = normalize_score(score)
        weights.setdefault(key, {})[qid] = float(q['question_weight'])
        if score >= float(q['escalation_score']):
            escalations.append(qid)
    domains = {k: weighted_average(v, weights[k], 100) for k, v in groups.items()}
    total = weighted_average(domains, c['domain_weights'], 100)
    return {'domain_scores': domains, 'score': total, 'rating': classify_risk(total, c), 'escalated_questions': escalations}


def calculate_criticality(scores, criteria, c):
    spec = c['criticality_model']
    for score in scores.values():
        if not number(score, 1, 5).is_integer():
            raise ValidationError('Criticality scores must be integers')
    total = weighted_average({k: normalize_score(v) for k, v in scores.items()}, spec['factor_weights'], 100)
    rules = spec['mandatory_criticality']
    if set(criteria) != set(rules['criteria']) or any(v not in rules['allowed_outcomes'] for v in criteria.values()):
        raise ValidationError('Invalid mandatory criticality criteria')
    rating = classify_risk(total, c)
    pending = 'unknown' in criteria.values()
    governed = 'critical' if 'applies' in criteria.values() else rating
    return {'score': total, 'calculated_rating': rating, 'governed_rating': governed, 'complete': not pending}


def determine_vendor_tier(inherent_rating, criticality, c):
    if not criticality['complete']:
        raise ValidationError('Criticality evaluation incomplete')
    return max(inherent_rating, criticality['governed_rating'], key=c['risk_rating_order'].get)


def calculate_control_effectiveness(dimensions, confidence, status, c):
    spec = c['control_effectiveness']
    if status not in spec['allowed_control_statuses']:
        raise ValidationError('Unknown control status')
    if confidence not in c['evidence_confidence']['factors']:
        raise ValidationError('Unknown evidence confidence')
    if status == 'not_applicable':
        raise ValidationError('N/A requires separately reviewed applicability; not supported in v1')
    if status in ('not_implemented', 'unverified', 'not_assessed'):
        raw = 0.0
    else:
        if any(v not in spec['rating_factors'].values() or isinstance(v, bool) for v in dimensions.values()):
            raise ValidationError('Invalid control rating factor')
        raw = weighted_average(dimensions, spec['dimension_weights'], 1)
        if dimensions['implementation'] == 0:
            raw = 0.0
    return {'raw': raw, 'adjusted': raw * c['evidence_confidence']['factors'][confidence], 'complete': status != 'not_assessed'}


def apply_risk_floors(score, domains, c):
    spec = c['residual_risk']['material_domain_risk_floors']
    count = sum(number(v, 0, 100) >= spec['severe_domain_threshold'] for v in domains.values())
    floor = None
    if spec['enabled'] and count:
        floor = spec['multiple_severe_domains']['minimum_governed_rating'] if count >= spec['multiple_severe_domains']['minimum_domain_count'] else spec['single_severe_domain']['minimum_governed_rating']
    rating = classify_risk(score, c)
    governed = max(rating, floor, key=c['risk_rating_order'].get) if floor else rating
    return {'calculated_rating': rating, 'governed_rating': governed, 'severe_domain_count': count, 'risk_floor': floor}


def calculate_residual_risk(domain_scores, domain_effectiveness, c):
    # These factors must come from reviewed control aggregation in later releases.
    if set(domain_scores) != set(domain_effectiveness) or set(domain_scores) != set(c['domain_weights']):
        raise ValidationError('Incomplete or unexpected risk domains')
    factor = c['residual_risk']['maximum_mitigation_factor']
    residuals = {k: number(v, 0, 100) * (1 - number(domain_effectiveness[k], 0, 1) * factor) for k, v in domain_scores.items()}
    total = weighted_average(residuals, c['domain_weights'], 100)
    return {'score': total, 'domain_scores': residuals, **apply_risk_floors(total, residuals, c)}


def evaluate_mandatory_gates(outcomes, c):
    spec = c['mandatory_control_gates']
    if set(outcomes) - set(spec['gates']):
        raise ValidationError('Unknown mandatory gate')
    blocking = []
    for gid in spec['gates']:
        status = outcomes.get(gid, 'pending')
        if status not in spec['allowed_statuses']:
            raise ValidationError(f'Invalid gate outcome: {gid}')
        # N/A and exception labels alone are not proof of authorization.
        if status != 'satisfied':
            blocking.append(gid)
    return {'blocking_gates': blocking, 'gate_inputs_complete': set(outcomes) == set(spec['gates']), 'activation_authorized': False}


def main():
    c = load_config()
    inventory = load_vendor_inventory(c)
    questionnaire = load_questionnaire(c)
    # Fixed illustrative input, independent of expected_vendor_tier labels.
    raw = [5, 4, 4, 3, 4, 4, 2, 3, 3, 3, 2, 2]
    domains = dict(zip(c['domain_weights'], [normalize_score(v) for v in raw]))
    inherent = weighted_average(domains, c['domain_weights'], 100)
    residual = calculate_residual_risk(domains, {k: 0.75 for k in domains}, c)
    criticality = calculate_criticality(dict(zip(c['criticality_model']['factor_weights'], [5, 5, 4, 4, 5, 3])), {k: 'does_not_apply' for k in c['criticality_model']['mandatory_criticality']['criteria']}, c)
    output = {
        'configuration_version': c['metadata']['configuration_version'],
        'inventory_rows': len(inventory),
        'unique_vendors': len({r['vendor_id'] for r in inventory}),
        'business_units': len({r['business_unit_id'] for r in inventory}),
        'expected_tier_distribution': dict(Counter(r['expected_vendor_tier'] for r in inventory)),
        'questionnaire_rows': len(questionnaire),
        'demonstration': {
            'inherent_score': inherent,
            'inherent_rating': classify_risk(inherent, c),
            'criticality': criticality,
            'vendor_tier': determine_vendor_tier(classify_risk(inherent, c), criticality, c),
            'residual': residual,
            'gate_evaluation': evaluate_mandatory_gates({}, c),
            'assessment_status': 'preliminary',
            'synthetic_example': True,
        },
    }
    print(json.dumps(output, indent=2, allow_nan=False))


if __name__ == '__main__':
    main()
