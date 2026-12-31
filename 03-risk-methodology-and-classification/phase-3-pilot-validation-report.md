# Phase 3 — Risk Methodology and Pilot Validation Report

## Nexora Financial Group
### Enterprise Third-Party Risk Management Program

---

## 1. Document Control

| Attribute | Details |
|---|---|
| Document ID | NFG-TPRM-VAL-003 |
| Document Title | Phase 3 Pilot Validation Report |
| Version | 1.0 |
| Prepared By | Motunrayo Bamiro, CISA |
| Document Owner | Enterprise Risk and Information Security |
| Executive Sponsor | Chief Information Security Officer |
| Validation Date | December 28, 2026 |
| Document Classification | Public - Professional Portfolio |
| Document Status | Proposed for Prototype Phase Closure |
| Approval Authority | Executive Risk Management Committee (Simulated) |

---

## 2. Executive Summary

Phase 3 of the Enterprise Third-Party Risk Management program focused on establishing a standardized, quantitative, configuration-driven methodology for assessing third-party risks.

The phase established the governance requirements, mathematical models, structured datasets, control mappings, Python calculation functions, automated tests, and continuous integration capabilities necessary to execute a preliminary enterprise vendor risk assessment pilot.

The integrated pilot successfully processed 25 synthetic third-party service relationships across 12 enterprise risk domains.

The Python risk scoring prototype successfully passed its initial 51 automated test cases and subsequently completed an integrated GitHub Actions workflow that generated consolidated assessment outputs.

The pilot demonstrates technical feasibility and successful implementation of the tested calculation scenarios.

All assessment results remain preliminary and are subject to simulated governance review, evidence validation, and authorized risk decisions.

---

## 3. Validation Objectives

The objectives of the validation exercise were to:

- Validate the quantitative risk assessment methodology.
- Confirm the accuracy of implemented scoring calculations.
- Evaluate structured assessment data integrity.
- Validate vendor criticality and governance tier determination.
- Confirm control effectiveness and residual risk calculations.
- Evaluate material domain risk safeguards.
- Confirm conservative mandatory control gate handling.
- Prevent automated vendor activation authorization.
- Demonstrate repeatable assessment execution.
- Generate traceable and structured assessment outputs.
- Identify limitations requiring further development.
- Establish readiness to proceed to Phase 4.

---

## 4. Validation Scope

The validation exercise covered the following components.

| Component | Validation Population |
|---|---:|
| Unique Third-Party Vendors | 24 |
| Third-Party Service Relationships | 25 |
| Enterprise Risk Domains | 12 |
| Inherent Risk Questions | 60 |
| Inherent Risk Responses | 1,500 |
| Business Criticality Factor Responses | 150 |
| Mandatory Criticality Determinations | 75 |
| Baseline Controls | 24 |
| Supplemental Controls | 6 |
| Total Proposed Controls | 30 |
| Control-to-Domain Mappings | 53 |
| Control Assessment Records | 750 |
| Domain-Level Risk Assessments | 300 |
| Initial Automated Test Cases | 51 |
| Mandatory Control Gate Determinations | 300 |

All records represent fictional enterprise scenarios.

No actual vendor evidence, confidential employer information, or production systems were included.

---

## 5. Reference Documentation

The pilot was developed using the following governance and technical documentation:

### Governance Documentation

- [Project Charter](../01-program-governance/project-charter.md)
- [Business Requirements](../01-program-governance/business-requirements.md)
- [Governance Operating Model](../01-program-governance/governance-operating-model.md)
- [TPRM Policy](../02-policies-and-procedures/tprm-policy.md)
- [TPRM Operating Standard](../02-policies-and-procedures/tprm-operating-standard.md)
- [TPRM Operating Procedures](../02-policies-and-procedures/tprm-operating-procedures.md)
- [RACI Matrix](../02-policies-and-procedures/raci-matrix.md)
- [Delegation of Authority](../02-policies-and-procedures/delegation-of-authority.md)
- [Risk Acceptance Standard](../02-policies-and-procedures/risk-acceptance-standard.md)
- [Exception Management Procedure](../02-policies-and-procedures/exception-management-procedure.md)

### Risk Methodology Documentation

- [Risk Assessment Methodology](risk-assessment-methodology.md)
- [Vendor Criticality Model](vendor-criticality-model.md)
- [Control Effectiveness Model](control-effectiveness-model.md)
- [Residual Risk Methodology](residual-risk-methodology.md)
- [Vendor Inventory Data Dictionary](vendor-inventory-data-dictionary.md)

---

## 6. Technical Implementation

The following components support the automated pilot.

| Component | Purpose |
|---|---|
| risk_scoring.py | Configuration-driven risk calculation functions |
| risk-scoring-config.yaml | Centralized scoring configuration |
| test_risk_scoring.py | Automated regression testing |
| requirements.txt | Python dependencies |
| run_pilot_assessment.py | Integrated assessment execution |
| risk-scoring-tests.yml | Continuous integration workflow |

### Technical Architecture

The pilot follows this processing sequence:

1. Load the risk scoring configuration.
2. Validate the vendor inventory.
3. Validate the inherent risk questionnaire.
4. Load synthetic inherent risk responses.
5. Calculate inherent risk scores.
6. Calculate business criticality.
7. Determine preliminary vendor governance tiers.
8. Validate control mapping relationships.
9. Evaluate control effectiveness.
10. Apply evidence confidence adjustments.
11. Calculate domain-level residual risk.
12. Calculate aggregate residual risk.
13. Apply material domain risk safeguards.
14. Evaluate mandatory control gates.
15. Identify assessment limitations.
16. Generate consolidated assessment outputs.

The pilot does not independently authorize vendor activation, risk acceptance, or policy exceptions.

---

## 7. Automated Testing Results

The initial automated regression test suite was executed through GitHub Actions.

| Testing Metric | Result |
|---|---|
| Total Tests Executed | 51 |
| Tests Passed | 51 |
| Tests Failed | 0 |
| Test Pass Rate | 100% |
| Test Execution Duration | 1.80 seconds |
| Python Version | 3.12 |
| CI Platform | GitHub Actions |
| Initial Validated Commit | b96e580 |
| Validation Date | December 28, 2026 |

### Tested Functional Areas

- Risk score normalization.
- Configuration validation.
- Invalid numerical input rejection.
- Vendor inventory validation.
- Questionnaire validation.
- Inherent risk calculations.
- Business criticality calculations.
- Vendor classification.
- Control effectiveness calculations.
- Residual risk calculations.
- Classification boundary conditions.
- Material domain risk floors.
- Mandatory control gate safeguards.
- Prevention of automated activation authorization.

The successful test results establish the expected behavior of the implemented test scenarios.

They do not establish complete test coverage or production readiness.

---

## 8. Integrated Pilot Execution Evidence

| Attribute | Result |
|---|---|
| Workflow Name | Enterprise TPRM Risk Scoring Tests |
| Workflow Run | 13 |
| Integrated Pilot Commit | 6a8ff4f |
| Branch | main |
| Workflow Status | Success |
| Total Workflow Duration | 21 seconds |
| Validation Job Duration | 13 seconds |
| Artifacts Generated | 1 |
| Artifact Size | 9.76 KB |
| Workflow Warnings | 1 |

### Execution Evidence

[GitHub Actions - Integrated Pilot Execution](https://github.com/Abibam1/Enterprise-third-party-risk-management-/actions/runs/52403070111)

### Generated Outputs

- pilot-vendor-risk-register.csv
- pilot-assessment-results.json

The generated files provide consolidated assessment records, detailed risk calculation information, governance conditions, and input dataset integrity references.

---

## 9. Enterprise Inherent Risk Distribution

| Risk Rating | Service Relationships | Percentage |
|---|---:|---:|
| Critical | 4 | 16% |
| High | 4 | 16% |
| Medium | 8 | 32% |
| Low | 9 | 36% |
| Total | 25 | 100% |

Average inherent risk score: 45.26.

These scores represent modeled third-party exposure before evaluated control mitigation.

---

## 10. Enterprise Residual Risk Distribution

| Governed Residual Rating | Service Relationships | Percentage |
|---|---:|---:|
| Critical | 0 | 0% |
| High | 2 | 8% |
| Medium | 10 | 40% |
| Low | 13 | 52% |
| Total | 25 | 100% |

Average residual risk score: 28.92.

### Modeled Risk Reduction

Average inherent risk: 45.26

Average residual risk: 28.92

Average score reduction: 16.34 points

Relative modeled reduction: approximately 36.1%

This reduction reflects the mathematical treatment of synthetic control assessment inputs.

It does not represent a measured reduction in actual incidents, financial losses, regulatory exposure, or operational disruptions.

---

## 11. Vendor Governance Tier Distribution

| Governance Tier | Service Relationships | Percentage |
|---|---:|---:|
| Critical | 5 | 20% |
| High | 6 | 24% |
| Medium | 5 | 20% |
| Low | 9 | 36% |
| Total | 25 | 100% |

Governance tiers remain distinct from residual risk ratings.

A Critical service relationship remains subject to enhanced oversight even when evaluated controls reduce its residual risk exposure.

### Required Oversight

| Governance Tier | Monitoring | Reassessment |
|---|---|---|
| Critical | Monthly | 12 Months |
| High | Quarterly | 12 Months |
| Medium | Semiannual | 24 Months |
| Low | Annual | 36 Months |

Event-driven reassessments apply to all tiers.

---

## 12. Control Assessment Results

| Implementation Status | Records |
|---|---:|
| Implemented | 433 |
| Partially Implemented | 160 |
| Not Implemented | 37 |
| Unverified | 31 |
| Not Assessed | 12 |
| Proposed Not Applicable | 77 |
| Total | 750 |

### Assessment Observations

The results demonstrate that the synthetic assessment population includes both favorable and unfavorable control conditions.

Control implementation alone does not establish operating effectiveness.

Mitigation credit remains dependent on the configured effectiveness methodology and evidence confidence assumptions.

Proposed non-applicable controls remain pending simulated review.

No actual evidence was independently inspected.

---

## 13. Mandatory Governance Gate Results

| Gate Status | Count |
|---|---:|
| Failed | 1 |
| Pending | 299 |
| Total | 300 |

### Assessment Authorization Results

| Authorization Status | Count |
|---|---:|
| Preliminary Assessments | 25 |
| Finalized Assessments | 0 |
| Vendor Activations Authorized | 0 |

The conservative treatment of unresolved mandatory gates demonstrates that favorable mathematical results do not independently authorize vendor activation.

---

## 14. Validation Findings

### VAL-FND-001: Missing Privileged Access MFA

| Attribute | Result |
|---|---|
| Vendor | Apex Cloud Solutions |
| Service | Enterprise Cloud Hosting |
| Service ID | SVC-000001 |
| Control ID | CTRL-004 |
| Mandatory Gate | MCG-004 |
| Inherent Risk Score | 80.70 |
| Residual Risk Score | 43.63 |
| Governance Tier | Critical |
| Validation Outcome | Passed |
| Governance Condition | Unresolved |

The synthetic assessment identified missing privileged access multifactor authentication.

The application retained the mandatory gate failure despite a reduction in the aggregate risk score.

Required Action:

- Investigate the control deficiency.
- Document a formal risk finding.
- Establish remediation requirements.
- Obtain supporting implementation evidence.
- Conduct authorized control verification.
- Prevent unauthorized activation.

---

### VAL-FND-002: Material Domain Risk Floor

| Attribute | Result |
|---|---|
| Vendor | Vertex Payment Systems |
| Service | Payment Processing |
| Calculated Residual Score | 57.88 |
| Calculated Residual Rating | Medium |
| Reputational Domain Score | 87.10 |
| Governed Residual Rating | High |
| Validation Outcome | Passed |

The application successfully applied a governance risk floor when an individual material risk domain exceeded the configured threshold.

The governed residual rating was elevated without altering the calculated aggregate score.

Required Action:

- Investigate the reputational risk exposure.
- Review supporting assessment assumptions.
- Determine appropriate risk treatment.
- Route the assessment to authorized reviewers.

---

### VAL-FND-003: Vendor Classification Discrepancies

Six service relationships received preliminary governance tiers that differed from their original expected classifications.

| Service | Expected Tier | Calculated Tier |
|---|---|---|
| AI Analytics Platform | High | Medium |
| Customer Support Platform | High | Medium |
| Business Consulting | Medium | Low |
| Procurement Portal | Medium | Low |
| Audit Advisory | Medium | Low |
| Development Sandbox | Medium | Low |

Required Action:

- Review the original classification assumptions.
- Evaluate questionnaire coverage.
- Review business dependency assumptions.
- Assess the appropriateness of scoring weights.
- Investigate mandatory classification criteria.
- Document authorized classification decisions.

Assessment responses must not be manipulated solely to produce predetermined classifications.

---

### VAL-FND-004: Unresolved Control Applicability

The pilot identified 77 proposed non-applicable control determinations.

The initial prototype conservatively retained these records without granting preliminary mitigation credit.

Required Action:

- Document applicability rationale.
- Perform authorized applicability reviews.
- Implement controlled exclusion functionality.
- Validate revised domain-level calculations.
- Preserve the original assessment history.

---

### VAL-FND-005: Incomplete Control Verification

The pilot identified:

- 37 unimplemented controls.
- 31 unverified controls.
- 12 unassessed controls.

These conditions require further due diligence, evidence collection, remediation, and assessment review.

---

### VAL-FND-006: CI Dependency Maintenance

The integrated GitHub Actions workflow reported a warning associated with actions/upload-artifact@v4 and its deprecated Node.js 20 runtime target.

The warning did not prevent successful pilot execution or artifact generation.

Required Action:

- Upgrade the artifact upload dependency to a supported version.
- Execute the revised workflow.
- Verify successful artifact generation.
- Record the dependency maintenance outcome.

---

## 15. Output Quality Assurance

| Validation Activity | Result |
|---|---|
| Service Identifier Uniqueness | Passed |
| Assessment Population Reconciliation | Passed |
| CSV and JSON Output Reconciliation | Passed |
| Inherent Risk Recalculation | Passed |
| Domain-Level Residual Risk Recalculation | Passed |
| Aggregate Residual Risk Recalculation | Passed |
| Risk Classification Threshold Review | Passed |
| Vendor Governance Tier Review | Passed |
| Material Domain Risk Floor Review | Passed |
| Control Assessment Count Reconciliation | Passed |
| Mandatory Gate Consistency Review | Passed |
| Unauthorized Activation Prevention | Passed |
| Input File Integrity Verification | Partially Verified |

The portfolio quality assurance review reconciled the generated CSV and JSON results and recalculated the implemented risk outputs.

Seven of eight recorded input file hashes were independently compared during the review.

The original YAML configuration was unavailable for independent hash comparison at the time of the review.

This limitation remains documented.

This review was a prototype quality assurance exercise and does not constitute independent Internal Audit assurance.

---

## 16. Outstanding Risks and Action Register

| Action ID | Outstanding Condition | Proposed Owner | Target Phase |
|---|---|---|---|
| ACT-001 | Missing privileged access MFA | Information Security and Business Owner | Phase 4 |
| ACT-002 | Six classification discrepancies | Enterprise Risk Management | Phase 4 |
| ACT-003 | Pending applicability reviews | TPRM Operations | Phase 4 |
| ACT-004 | Unimplemented controls | Business Owners and Control Owners | Phase 4 |
| ACT-005 | Unverified and unassessed controls | TPRM Operations | Phase 4 |
| ACT-006 | Pending mandatory gate determinations | Authorized Control Reviewers | Phase 4 |
| ACT-007 | Supplemental control governance approval | Executive Risk Management Committee | Phase 4 |
| ACT-008 | CI dependency maintenance | GRC Engineering | Phase 3 Closure |
| ACT-009 | Additional integration regression tests | GRC Engineering | Phase 6 |
| ACT-010 | Persistent database implementation | GRC Engineering | Phase 6 |
| ACT-011 | Role-based access and authorization | GRC Engineering and IAM | Phase 6 |
| ACT-012 | Executive risk reporting | TPRM Program Lead | Phase 7 |
| ACT-013 | Independent configuration hash comparison | GRC Engineering | Phase 3 Closure |

The proposed action owners represent simulated organizational responsibilities.

They do not constitute actual assignments or management approvals.

---

## 17. Phase 3 Acceptance Criteria

| Acceptance Criterion | Status |
|---|---|
| Risk Methodology Documentation | Complete |
| Vendor Inventory Dataset | Complete |
| Inherent Risk Questionnaire | Complete |
| Vendor Criticality Model | Complete |
| Control Effectiveness Model | Complete |
| Residual Risk Methodology | Complete |
| Configuration-Driven Python Engine | Complete |
| Automated Regression Test Suite | Complete |
| Initial 51 Automated Tests | Passed |
| Synthetic Assessment Datasets | Complete |
| Integrated Pilot Execution | Passed |
| Consolidated Assessment Outputs | Generated |
| Output Calculation Reconciliation | Passed |
| Mandatory Gate Safeguards | Demonstrated |
| Unauthorized Activation Prevention | Demonstrated |
| CI Dependency Warning Resolution | Pending |
| Pilot Output Evidence Preservation | Pending |
| Final README Update | Pending |
| Simulated Governance Approval | Pending |

---

## 18. Implementation Limitations

The following limitations apply to the completed pilot:

- All vendors and assessment records are fictional.
- Control evidence was not independently inspected.
- Supplemental controls remain proposed.
- Control applicability approvals remain outstanding.
- Risk model calibration remains incomplete.
- Risk acceptance workflows are not fully implemented.
- Exception authorization is not fully implemented.
- Role-based access controls are not yet implemented.
- Persistent database integration remains outstanding.
- Continuous monitoring functionality remains outstanding.
- Executive dashboards remain under development.
- Automated test coverage does not encompass every enterprise workflow.
- One input file integrity comparison remains outstanding.
- Production security and performance testing have not been conducted.

The pilot must not be represented as a production-ready enterprise GRC platform.

---

## 19. Proposed Phase Closure Decision

### Technical Validation Decision

PASS WITH DOCUMENTED LIMITATIONS.

The Phase 3 prototype has demonstrated successful integrated assessment execution, quantitative calculation functionality, structured output generation, and conservative governance safeguards.

### Proposed Project Decision

Recommend conditional closure of Phase 3 following completion of the remaining closure activities.

Outstanding operational risk decisions, evidence reviews, applicability determinations, and remediation requirements will transition into Phase 4.

No vendor risk acceptance, policy exception, or activation authorization is granted by this report.

Final simulated governance approval remains pending.

---

## 20. Transition to Phase 4

Phase 4 will focus on Third-Party Due Diligence and Risk Treatment.

Planned capabilities include:

- Risk-based due diligence requirements.
- Vendor security questionnaires.
- SOC 1 and SOC 2 report assessment.
- Evidence collection and validation.
- Control deficiency identification.
- Formal findings management.
- Risk treatment determination.
- Remediation tracking.
- Risk acceptance workflows.
- Exception management.
- Escalation and management reporting.
- Authorized assessment decisions.

The Phase 3 pilot results will serve as synthetic input for these activities.

---

## 21. Approval Record

| Role | Decision | Status |
|---|---|---|
| TPRM Program Lead | Recommend Conditional Prototype Closure | Proposed |
| Information Security | Technical and Control Review | Pending |
| Enterprise Risk Management | Methodology and Risk Review | Pending |
| Executive Risk Management Committee | Phase Closure Authorization | Pending |

No actual governance approval has been granted.

---

## 22. Document Revision History

| Version | Date | Description | Author |
|---|---|---|---|
| 1.0 | December 28, 2026 | Initial Phase 3 pilot validation report | Motunrayo Bamiro |

---

## 23. Phase 3 Final Validation and Closure Addendum

**Date:** December 31, 2026  
**Prepared By:** Motunrayo Bamiro, CISA  
**Document Version:** 1.1  
**Closure Type:** Conditional Prototype Closure  

### 23.1 Configuration Integrity Verification

The outstanding configuration integrity verification was
completed on December 31, 2026.

The original risk-scoring-config.yaml file was retrieved
from the validated pilot source commit and independently
compared against the SHA-256 hash recorded in the
original pilot assessment results.

| Attribute | Result |
|---|---|
| Configuration ID | NFG-TPRM-CONFIG-001 |
| Configuration Version | 1.0.0 |
| Original Pilot Commit | 6a8ff4f |
| Hash Algorithm | SHA-256 |
| Verification Result | Exact Match |
| Input Files Verified | 8 of 8 |
| Hash Discrepancies | 0 |

Verified configuration SHA-256:

`349f2e87c5ae511e0d16d7fffe536d0b222ed4e2112bb68772d57f1672c85dbb`

All eight pilot input files successfully matched their
recorded historical SHA-256 hashes.

Additional configuration validation confirmed:

- Successful YAML parsing.
- Risk domain weights total 100%.
- Business criticality factor weights total 100%.
- Control effectiveness dimension weights total 100%.
- Twelve mandatory control gates are defined.
- Production approval remains false.

ACT-013: CLOSED.

### 23.2 Continuous Integration Dependency Maintenance

The GitHub Actions artifact upload dependency was
upgraded from version 4 to version 6.

| Attribute | Result |
|---|---|
| Updated Dependency | actions/upload-artifact@v6 |
| Regression Workflow Run | 17 |
| Workflow Status | Successful |
| Confirmation Workflow Run | 18 |
| Confirmation Commit | b1b0b08 |
| Confirmation Status | Successful |
| Confirmation Duration | 22 seconds |

Successful execution following the dependency upgrade
has been confirmed.

The absence of the previous runtime deprecation warning
requires confirmation from the workflow annotations.

ACT-008: Implementation completed; warning verification
remains outstanding.

### 23.3 Historical Evidence Preservation

The original pilot assessment outputs were preserved
through repository commit f543f79.

Supporting evidence:

- [Pilot Results Directory](pilot-results/)
- [Pilot Vendor Risk Register](pilot-results/pilot-vendor-risk-register.csv)
- [Detailed Assessment Results](pilot-results/pilot-assessment-results.json)

The preserved outputs represent a historical assessment
baseline and must not be manually altered.

### 23.4 Final Technical Acceptance Summary

| Acceptance Criterion | Status |
|---|---|
| Governance and Risk Methodology | Complete |
| Python Risk Scoring Prototype | Operational |
| Initial Automated Tests | 51 of 51 Passed |
| Integrated Pilot Execution | Passed |
| Service Relationships Assessed | 25 of 25 |
| Control Assessment Records | 750 |
| Risk Domains Assessed | 12 of 12 |
| Domain-Level Assessments | 300 |
| Input Integrity Verification | 8 of 8 Passed |
| Dependency Upgrade Execution | Passed |
| Pilot Output Preservation Commit | Complete |
| Unauthorized Vendor Activations | 0 |

### 23.5 Outstanding Governance Conditions

The following conditions remain subject to further
development and simulated governance review:

- 77 proposed non-applicable control determinations.
- 37 unimplemented controls.
- 31 unverified controls.
- 12 unassessed controls.
- Six vendor classification discrepancies.
- 299 pending mandatory gate determinations.
- One failed mandatory control gate.
- Supplemental control governance approval.
- Independent model calibration.
- Formal risk treatment and acceptance decisions.

All 25 service assessments remain preliminary.

### 23.6 Phase Closure Decision

Technical validation outcome:

PASS WITH DOCUMENTED LIMITATIONS.

Phase 3 is eligible for conditional portfolio prototype
closure following completion of the project documentation
updates.

Outstanding operational risk and control issues will
transition into Phase 4.

Outstanding engineering enhancements will be addressed
in Phase 6.

This decision does not represent formal enterprise
governance approval, vendor activation authorization,
regulatory certification, or production readiness.

### 23.7 Phase 4 Transition

Phase 4: Due Diligence and Risk Treatment.

The validated Phase 3 assessment outputs will serve as
the baseline for developing evidence-based due diligence,
control findings, remediation tracking, risk acceptance,
exception management and escalation workflows.

### 23.8 Revision History Addendum

| Version | Date | Description |
|---|---|---|
| 1.1 | December 31, 2026 | Completed configuration integrity verification, documented CI dependency maintenance and established conditional prototype closure criteria. |

---
## Disclaimer

This document forms part of an independent professional cybersecurity governance, risk management, compliance, and GRC engineering portfolio.

Nexora Financial Group and all associated vendors, assessments, findings, and governance activities are fictional.

The reported engineering results relate exclusively to the implemented portfolio prototype and its synthetic datasets.

---

**Prepared by Motunrayo Bamiro, CISA**

Cybersecurity Governance | Enterprise Risk Management |
Third-Party Risk Management | GRC Engineering

---
