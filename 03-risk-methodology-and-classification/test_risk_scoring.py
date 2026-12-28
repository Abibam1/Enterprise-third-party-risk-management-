"""Nexora Phase 3 regression tests for the calculation prototype."""
from collections import Counter
from copy import deepcopy
import csv

import pytest
import risk_scoring as rs


@pytest.fixture
def config():
    return rs.load_config()


@pytest.mark.parametrize('score, expected', [(1,0),(2,25),(3,50),(4,75),(5,100)])
def test_normalization(score, expected):
    assert rs.normalize_score(score) == expected


@pytest.mark.parametrize('score', [0,6,True,'5',float('nan'),float('inf')])
def test_invalid_response(score):
    with pytest.raises(rs.ValidationError):
        rs.normalize_score(score)


@pytest.mark.parametrize('score, rating', [(0,'low'),(34.99,'low'),(35,'medium'),(59.999,'medium'),(60,'high'),(79.99,'high'),(80,'critical'),(100,'critical')])
def test_thresholds(config, score, rating):
    assert rs.classify_risk(score, config) == rating


@pytest.mark.parametrize('section', ['domain','criticality','control','threshold','mitigation'])
def test_invalid_configuration(config, section):
    c = deepcopy(config)
    if section == 'domain':
        c['domain_weights']['cybersecurity'] = 19
    elif section == 'criticality':
        c['criticality_model']['factor_weights']['business_interruption'] = 29
    elif section == 'control':
        c['control_effectiveness']['dimension_weights']['design'] = 0.20
    elif section == 'threshold':
        c['risk_thresholds']['high'] = 35
    else:
        c['residual_risk']['maximum_mitigation_factor'] = 1.1
    with pytest.raises(rs.ValidationError):
        rs.validate_config(c)


def test_inventory(config):
    rows = rs.load_vendor_inventory(config)
    pilot = config['pilot_dataset']
    assert len(rows) == pilot['expected_service_relationships']
    assert len({r['vendor_id'] for r in rows}) == pilot['expected_unique_vendors']
    assert len({r['business_unit_id'] for r in rows}) == pilot['expected_business_units']
    assert Counter(r['expected_vendor_tier'] for r in rows) == pilot['expected_tier_distribution']


@pytest.mark.parametrize('defect', ['duplicate','boolean','data_access','vendor_master'])
def test_invalid_inventory(config, tmp_path, defect):
    rows = rs.load_vendor_inventory(config)
    if defect == 'duplicate':
        rows.append(rows[0].copy())
    elif defect == 'boolean':
        rows[0]['data_access'] = 'yes'
    elif defect == 'data_access':
        rows[0]['data_access'] = 'false'
        rows[0]['restricted_data_access'] = 'true'
    else:
        row = rows[0].copy()
        row['service_id'] = 'SVC-999999'
        row['vendor_name'] = 'Conflicting name'
        rows.append(row)
    path = tmp_path / 'invalid.csv'
    with path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=config['inventory']['required_columns'])
        writer.writeheader()
        writer.writerows(rows)
    with pytest.raises(rs.ValidationError):
        rs.load_vendor_inventory(config, path)


@pytest.mark.parametrize('answer, expected', [(1,0),(3,50),(5,100)])
def test_questionnaire_and_inherent(config, answer, expected):
    questions = rs.load_questionnaire(config)
    result = rs.calculate_inherent_risk({q['question_id']: answer for q in questions}, questions, config)
    assert result['score'] == pytest.approx(expected)


def test_missing_answer(config):
    questions = rs.load_questionnaire(config)
    answers = {q['question_id']: 3 for q in questions[1:]}
    with pytest.raises(rs.ValidationError):
        rs.calculate_inherent_risk(answers, questions, config)


def test_criticality(config):
    scores = dict(zip(['business_interruption','critical_service_dependency','customer_financial_impact','vendor_substitutability','recovery_time_sensitivity','dependency_concentration'], [5,5,4,4,5,3]))
    criteria = {k:'does_not_apply' for k in config['criticality_model']['mandatory_criticality']['criteria']}
    result = rs.calculate_criticality(scores, criteria, config)
    assert result['score'] == pytest.approx(90)
    assert rs.determine_vendor_tier('low', result, config) == 'critical'
    scores = dict.fromkeys(scores, 1)
    criteria['MCC-002'] = 'applies'
    result = rs.calculate_criticality(scores, criteria, config)
    assert result['calculated_rating'] == 'low'
    assert result['governed_rating'] == 'critical'
    criteria['MCC-001'] = 'unknown'
    result = rs.calculate_criticality(scores, criteria, config)
    with pytest.raises(rs.ValidationError):
        rs.determine_vendor_tier('low', result, config)


def test_control_effectiveness(config):
    result = rs.calculate_control_effectiveness({'design':1,'implementation':.75,'operating_effectiveness':.5}, 'high', 'implemented', config)
    assert result['raw'] == pytest.approx(.7125)
    assert result['adjusted'] == pytest.approx(.534375)


@pytest.mark.parametrize('status', ['not_implemented','unverified','not_assessed'])
def test_zero_control_credit(config, status):
    result = rs.calculate_control_effectiveness({}, 'strong', status, config)
    assert result['adjusted'] == 0
    assert result['complete'] == (status != 'not_assessed')


@pytest.mark.parametrize('effectiveness,expected', [(0,100),(.25,80),(.5,60),(.75,40),(1,20)])
def test_residual(config, effectiveness, expected):
    domains = dict.fromkeys(config['domain_weights'],100)
    result = rs.calculate_residual_risk(domains, dict.fromkeys(domains,effectiveness), config)
    assert result['score'] == pytest.approx(expected)


def test_vertex_example(config):
    keys = ['cybersecurity','data_privacy','operational','regulatory_compliance','information_technology','business_continuity','financial','contractual','fourth_party','concentration','artificial_intelligence','reputational']
    domains = dict(zip(keys,[100,75,75,50,75,75,25,50,50,50,25,25]))
    assert rs.weighted_average(domains,config['domain_weights'],100) == pytest.approx(68.5)
    result = rs.calculate_residual_risk(domains,dict.fromkeys(domains,.75),config)
    assert result['score'] == pytest.approx(27.4)
    assert result['governed_rating'] == 'low'


def test_risk_floors(config):
    domains = dict.fromkeys(config['domain_weights'],10)
    domains['cybersecurity'] = 90
    score = rs.weighted_average(domains,config['domain_weights'],100)
    result = rs.apply_risk_floors(score,domains,config)
    assert score == pytest.approx(26)
    assert result['calculated_rating'] == 'low'
    assert result['governed_rating'] == 'high'
    domains['data_privacy'] = 80
    score = rs.weighted_average(domains,config['domain_weights'],100)
    assert rs.apply_risk_floors(score,domains,config)['governed_rating'] == 'critical'


@pytest.mark.parametrize('status', ['failed','pending','not_applicable','permitted_exception_authorized'])
def test_gate_blocks_unverified_outcome(config,status):
    outcomes = dict.fromkeys(config['mandatory_control_gates']['gates'],'satisfied')
    outcomes['MCG-004'] = status
    result = rs.evaluate_mandatory_gates(outcomes,config)
    assert 'MCG-004' in result['blocking_gates']
    assert result['activation_authorized'] is False


def test_missing_gates(config):
    result = rs.evaluate_mandatory_gates({},config)
    assert len(result['blocking_gates']) == 12
    assert result['gate_inputs_complete'] is False


def test_satisfied_gates_do_not_authorize_activation(config):
    outcomes = dict.fromkeys(config['mandatory_control_gates']['gates'],'satisfied')
    result = rs.evaluate_mandatory_gates(outcomes,config)
    assert result['blocking_gates'] == []
    assert result['activation_authorized'] is False
