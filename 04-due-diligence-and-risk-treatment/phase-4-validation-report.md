
# Enterprise Third-Party Risk Management
## Phase 4 — Due Diligence and Risk Treatment Validation Report

---

## 1. Document Control

| Attribute | Details |
|---|---|
| Organization | Nexora Financial Group (NFG) |
| Program | Enterprise Third-Party Risk Management |
| Project Phase | Phase 4 — Due Diligence and Risk Treatment |
| Document Owner | Enterprise Risk and Information Security |
| Prepared By | Motunrayo Bamiro, CISA |
| Version | 1.0 |
| Report Date | December 31, 2026 |
| Classification | Public — Simulated Enterprise Portfolio |
| Technical Validation Status | Successful within tested scope |
| Portfolio Phase Status | Ready for closure |
| Enterprise Approval Status | Not applicable — Simulated environment |

---

## 2. Executive Summary

Phase 4 of the Enterprise Third-Party Risk Management
program established a structured framework for vendor
due diligence, evidence evaluation, findings management,
remediation, risk acceptance, policy exceptions and
risk escalation.

The phase extended the risk assessment capabilities
developed during Phase 3 by translating selected
governance requirements into executable Python
business rules.

The implementation included structured synthetic
datasets, governance documentation, automated
validation logic, regression testing and continuous
integration through GitHub Actions.

The Phase 4 regression suite successfully executed
54 automated test cases in GitHub Actions with no
reported test failures.

Both Phase 3 and Phase 4 validation jobs completed
successfully in workflow run #39.

The results demonstrate the feasibility of applying
policy-as-code principles to enterprise third-party
risk management.

This project represents a simulated enterprise
prototype and does not constitute a production
deployment or independent compliance certification.

---

## 3. Phase Objectives

Phase 4 was designed to achieve the following objectives:

1. Establish risk-based vendor due diligence requirements.
2. Standardize vendor security assessments.
3. Establish SOC 1 and SOC 2 report review procedures.
4. Define evidence validation requirements.
5. Maintain traceability across vendor evidence records.
6. Establish findings management and remediation processes.
7. Define risk treatment alternatives.
8. Establish risk acceptance governance safeguards.
9. Establish policy exception governance safeguards.
10. Define risk escalation requirements.
11. Translate selected governance requirements into Python.
12. Establish automated regression testing.
13. Integrate risk treatment validation into continuous integration.
14. Preserve reproducible technical validation evidence.

---

## 4. Deliverables Register

| ID | Deliverable | Repository Artifact | Status |
|---|---|---|---|
| P4-001 | Vendor Due Diligence Framework | vendor-due-diligence-framework.md | Completed |
| P4-002 | Due Diligence Requirements Matrix | due-diligence-requirements-matrix.csv | Completed |
| P4-003 | Vendor Security Questionnaire | vendor-security-questionnaire.xlsx | Completed |
| P4-004 | SOC Report Review Procedure | soc-report-review-procedure.md | Completed |
| P4-005 | SOC Report Review Template | soc-report-review-template.xlsx | Completed |
| P4-006 | Evidence Validation Standard | evidence-validation-standard.md | Completed |
| P4-007 | Vendor Evidence Register | vendor-evidence-register.csv | Completed |
| P4-008 | Risk Treatment Methodology | risk-treatment-methodology.md | Completed |
| P4-009 | Findings Management Procedure | findings-management-procedure.md | Completed |
| P4-010 | Vendor Findings Register | vendor-findings-register.csv | Completed |
| P4-011 | Remediation Action Register | remediation-action-register.csv | Completed |
| P4-012 | Risk Acceptance Register | risk-acceptance-register.csv | Completed |
| P4-013 | Policy Exception Register | exception-register.csv | Completed |
| P4-014 | Risk Escalation Matrix | risk-escalation-matrix.csv | Completed |
| P4-015 | Python Risk Treatment Engine | risk_treatment.py | Completed |
| P4-016 | Automated Regression Tests | test_risk_treatment.py | Validated |
| P4-017 | Phase 4 Validation Report | phase-4-validation-report.md | Ready for publication |

The identifiers above represent Phase 4 working
deliverable identifiers rather than replacements
for the original project charter identifiers.

---

## 5. Enterprise Data Architecture

Phase 4 establishes structured relationships between
vendor assessments, supporting evidence and
risk treatment activities.

```mermaid
flowchart TD
    A[Vendor and Service Records] --> B[Risk Assessment]
    B --> C[Due Diligence]
    C --> D[Evidence Evaluation]
    D --> E[Vendor Findings]
    E --> F[Remediation Actions]
    E --> G[Risk Acceptance Requests]
    E --> H[Policy Exception Requests]
    F --> I[Risk Treatment Validation Engine]
    G --> I
    H --> I
    J[Risk Escalation Matrix] --> I
    I --> K[Validation Results]
    I --> L[Governance Review Alerts]
    K --> M[Authorized Human Review]
    L --> M
```

The architecture maintains separation between:

- Vendor and service records.
- Assessment records.
- Supporting evidence.
- Findings.
- Remediation activities.
- Risk acceptance decisions.
- Policy exception decisions.
- Escalation requirements.

The Python engine provides governance decision
support and does not independently authorize
vendor activation or risk acceptance.

---

## 6. Synthetic Dataset Inventory

The following record counts were reported in the
Phase 4 local validation milestone.

| Dataset | Reported Record Count |
|---|---:|
| Vendor evidence records | 750 |
| Vendor finding candidates | 323 |
| Proposed remediation actions | 520 |
| Draft risk acceptance requests | 6 |
| Draft policy exception requests | 6 |
| Escalation and notification rules | 30 |
| Total records | 1,635 |

The record counts represent synthetic portfolio data.

Finding candidates are not necessarily formally
issued findings.

Proposed remediation actions do not represent
completed corrective actions.

Draft risk acceptance and exception requests
do not represent authorized governance decisions.

The earlier local validation summary reported
1,631 processed records. The difference of four
records must be reconciled against the source
registers and execution report before the aggregate
processed-record count is relied upon.

Supporting local report:

[risk-treatment-validation-preview.json](risk-treatment-validation-preview.json)

---

## 7. Governance Business Rules

### 7.1 Finding Escalation Requirements

| Finding Severity | Escalation Deadline |
|---|---|
| Critical | Immediately and no later than 24 hours |
| High | Within 2 business days |
| Medium | Within 5 business days |
| Low | Within 10 business days |

Escalation deadlines originate from finding
identification.

### 7.2 Remediation Requirements

| Finding Severity | Remediation Target |
|---|---:|
| Critical | 15 calendar days |
| High | 30 calendar days |
| Medium | 90 calendar days |
| Low | 180 calendar days |

Remediation deadlines originate from formal
finding issuance.

Authorized extensions must preserve the original
deadline and associated approval history.

### 7.3 Risk Acceptance Requirements

| Residual Risk Rating | Maximum Duration | Proposed Approval Authority |
|---|---:|---|
| Critical | 30 days | Executive Risk Management Committee |
| High | 90 days | Designated Executive Risk Owner |
| Medium | 180 days | Authorized Business Management |
| Low | 365 days | Delegated Business Risk Owner |

Stricter finding-level, mandatory control and
regulatory requirements take precedence over
general risk acceptance authority.

Risk acceptance does not:

- Establish that remediation has occurred.
- Automatically close an unresolved finding.
- Authorize a non-waivable policy deviation.
- Independently authorize vendor activation.
- Eliminate monitoring obligations.
- Override legal or regulatory requirements.

---

## 8. Python Risk Treatment Engine

### 8.1 Implementation

Source file:

[risk_treatment.py](risk_treatment.py)

The prototype translates selected documented
governance requirements into executable
validation logic.

### 8.2 Implemented Capabilities

| Capability | Implementation Status |
|---|---|
| CSV register ingestion | Implemented |
| Duplicate identifier detection | Implemented |
| Cross-register reference validation | Implemented |
| Vendor and assessment scope validation | Implemented |
| Remediation deadline calculation | Implemented |
| Escalation deadline calculation | Implemented |
| Finding lifecycle validation | Implemented |
| Circular remediation dependency detection | Implemented |
| Overdue remediation detection | Implemented |
| Risk acceptance eligibility screening | Implemented |
| Acceptance duration validation | Implemented |
| Policy exception screening | Implemented |
| Finding closure prerequisite screening | Implemented |
| Structured JSON validation reporting | Implemented |
| Full escalation rule execution | Partial |
| Automated stakeholder notification | Not implemented |
| Production approval enforcement | Not implemented |

### 8.3 Design Principles

The engine follows these design principles:

- Fail-closed governance screening.
- Traceability across structured risk records.
- Separation of risk assessment and approval.
- Preservation of historical risk decisions.
- Repeatable validation.
- Human accountability.
- Conservative handling of missing information.

The engine identifies conditions requiring
governance review rather than granting approval
authority.

---

## 9. Automated Regression Testing

### 9.1 Test Implementation

Test suite:

[test_risk_treatment.py](test_risk_treatment.py)

Testing framework:

- Python
- Pytest
- GitHub Actions
- JUnit XML

### 9.2 Test Coverage

The regression suite addresses selected scenarios
in the following categories:

- Remediation deadline calculations.
- Escalation deadline calculations.
- Business-day calculations.
- Finding lifecycle transitions.
- Duplicate record detection.
- Invalid CSV structures.
- Broken record references.
- Circular remediation dependencies.
- Overdue remediation.
- Risk acceptance eligibility.
- Excessive acceptance duration.
- Expired risk acceptance.
- External verification requirements.
- Unsupported finding closure.
- Self-validation restrictions.
- Separation of risk acceptance and finding closure.

### 9.3 Verified GitHub Actions Results

| Metric | Verified Result |
|---|---|
| Test execution date | December 31, 2026 |
| Test framework | Pytest |
| Tests passed | 54 |
| Tests failed | 0 |
| Test pass rate | 100% |
| Pytest execution time | 0.42 seconds |
| Phase 4 job duration | 17 seconds |
| Overall workflow duration | 20 seconds |
| Successful CI jobs | 2 of 2 |
| Workflow artifacts generated | 2 |
| Phase 4 XML evidence upload | Successful |

Actual observed terminal output:

```text
54 passed in 0.42s
```

A 100% test pass rate does not establish
100% code coverage, control coverage or
production readiness.

---

## 10. Continuous Integration Architecture

Workflow configuration:

[risk-scoring-tests.yml](../.github/workflows/risk-scoring-tests.yml)

The workflow contains independent validation jobs
for Phase 3 and Phase 4.

```mermaid
flowchart TD
    A[Commit or Pull Request] --> B[GitHub Actions]
    B --> C[Phase 3 Risk Scoring Validation]
    B --> D[Phase 4 Risk Treatment Validation]
    C --> E[Risk Scoring Regression Tests]
    E --> F[Pilot Assessment Execution]
    D --> G[Python Syntax Validation]
    G --> H[Risk Treatment Regression Tests]
    H --> I[JUnit XML Evidence]
    F --> J[Workflow Results]
    I --> J
```

### 10.1 Combined Engineering Milestones

| Phase | Previously Verified Test Count |
|---|---:|
| Phase 3 — Risk Scoring | 51 |
| Phase 4 — Risk Treatment | 54 |
| Combined milestone test count | 105 |

Both validation jobs succeeded in workflow run #39.

The Phase 4 count was directly verified from
workflow #39 execution logs.

The Phase 3 count represents its previously
verified testing milestone. Its exact count in
workflow #39 was not separately inspected.

---

## 11. Defect Investigation and Corrective Action

### 11.1 Defect Record

| Attribute | Details |
|---|---|
| Defect ID | P4-DEF-001 |
| Defect Type | Missing source artifact |
| Failed Workflow | Run #38 |
| Failed Commit | e6964b8 |
| Affected Component | Phase 4 validation job |
| Failure Stage | Python syntax validation |
| Status | Resolved and retested |

### 11.2 Observed Error

```text
[Errno 2] No such file or directory: 'risk_treatment.py'
```

The validation job could not locate the required
Python source file.

Consequently, the regression tests did not execute
and the expected JUnit XML artifact was not generated.

The artifact upload failure was a downstream
consequence of the missing source file.

### 11.3 Root Cause

The local JSON validation preview had been uploaded
to the Phase 4 directory, but the required Python
engine source file had not been included.

The failure was therefore attributable to an
incomplete repository artifact upload rather than
a confirmed Python syntax defect.

### 11.4 Corrective Action

The missing risk_treatment.py source file was
uploaded to the correct Phase 4 directory.

Corrective commit:

99989ef

Commit description:

Add missing Python risk treatment engine source file

No change to the Python business logic was required
to resolve the observed defect.

### 11.5 Retesting

| Retest Activity | Result |
|---|---|
| Repository checkout | Passed |
| Python environment setup | Passed |
| Dependency installation | Passed |
| Python syntax validation | Passed |
| Automated risk treatment tests | Passed |
| Testing evidence artifact upload | Passed |
| Phase 3 validation | Passed |
| Overall workflow | Successful |

Corrective workflow run #39 completed successfully.

### 11.6 Preventive Recommendations

- Verify required source files before committing.
- Confirm expected filenames and extensions.
- Preserve source code separately from execution outputs.
- Maintain repository artifact inventories.
- Review CI failure logs in execution order.
- Preserve failed and successful workflow references.
- Consider automated repository completeness checks.

---

## 12. Validation Evidence Register

| Evidence ID | Evidence Description | Result |
|---|---|---|
| P4-VAL-001 | Local validation preview | Preserved in repository |
| P4-VAL-002 | Python engine source code | Committed |
| P4-VAL-003 | Automated regression test source | Committed |
| P4-VAL-004 | Failed CI workflow #38 | Historical failure |
| P4-VAL-005 | Corrective commit 99989ef | Completed |
| P4-VAL-006 | Successful CI workflow #39 | Verified |
| P4-VAL-007 | Phase 4 execution log | 54 tests passed |
| P4-VAL-008 | JUnit XML artifact upload | Successful |

### 12.1 GitHub Execution References

- [Failed CI workflow #38](https://github.com/Abibam1/Enterprise-third-party-risk-management-/actions/runs/53025396226)
- [Successful CI workflow #39](https://github.com/Abibam1/Enterprise-third-party-risk-management-/actions/runs/53039973132)
- [Phase 4 regression execution logs](https://github.com/Abibam1/Enterprise-third-party-risk-management-/actions/runs/53039973132/job/164236785836)
- [Corrective commit](https://github.com/Abibam1/Enterprise-third-party-risk-management-/commit/99989ef)

### 12.2 Evidence Artifacts

The workflow is configured to generate:

- enterprise-tprm-pilot-results
- enterprise-tprm-risk-treatment-test-results

The Phase 4 testing artifact contains the
risk-treatment-test-results.xml report.

Workflow artifact retention is configured for
30 days.

Permanent preservation of downloaded testing
evidence remains a recommended follow-up activity.

---

## 13. Governance Safeguard Evaluation

| Governance Requirement | Prototype Evaluation |
|---|---|
| No automatic vendor activation | Decision-support design |
| No automatic risk acceptance | Decision-support design |
| Independent validation requirements | Selected scenarios tested |
| Unsupported finding closure prevention | Tested |
| Expired risk acceptance detection | Tested |
| Risk acceptance duration limitations | Selected scenarios tested |
| Missing or invalid record references | Tested |
| Duplicate record identification | Tested |
| Remediation dependency validation | Tested |
| Non-waivable requirement safeguards | Screening only |
| Human approval identity verification | External verification required |
| Production segregation of duties | Not independently validated |
| Enterprise RBAC enforcement | Future implementation |

These evaluations describe the implemented prototype
and selected automated test scenarios.

They do not constitute an independent audit opinion
or certification of control operating effectiveness.

---

## 14. Outstanding Limitations

| ID | Limitation | Recommended Treatment |
|---|---|---|
| LIM-P4-001 | Full execution of all 30 escalation rules is incomplete | Extend automation coverage |
| LIM-P4-002 | Approved enterprise holiday calendar unavailable | Implement jurisdiction-specific calendars |
| LIM-P4-003 | Human approval identity requires external verification | Integrate identity and authorization controls |
| LIM-P4-004 | Automated stakeholder notifications not implemented | Develop notification integrations |
| LIM-P4-005 | Production RBAC not implemented | Develop role-based authorization |
| LIM-P4-006 | Synthetic data only | Validate against authorized production data before deployment |
| LIM-P4-007 | Formal enterprise approval not obtained | Obtain authorized stakeholder approval for real deployment |
| LIM-P4-008 | Comprehensive code coverage not measured | Implement coverage reporting |
| LIM-P4-009 | GitHub artifacts have limited retention | Preserve permanent validation evidence |
| LIM-P4-010 | Local aggregate record counts differ | Reconcile source counts and execution output |
| LIM-P4-011 | Complete requirement-to-test traceability remains outstanding | Develop comprehensive traceability matrix |

These limitations are carried forward into
subsequent project phases where applicable.

---

## 15. Phase 4 Exit Criteria

| Exit Criterion | Status |
|---|---|
| Due diligence framework established | Met |
| Evidence validation requirements documented | Met |
| Findings management procedure established | Met |
| Remediation register established | Met |
| Risk acceptance register established | Met |
| Policy exception register established | Met |
| Risk escalation matrix established | Met |
| Python risk treatment engine implemented | Met within prototype scope |
| Automated regression suite implemented | Met |
| Phase 4 GitHub validation successful | Met |
| Existing Phase 3 pipeline preserved | Met |
| Identified CI defect resolved | Met |
| Outstanding limitations documented | Met |
| Validation report published | Pending commit |
| Main README updated | Pending |
| Permanent testing artifact preservation | Follow-up required |

### Exit Recommendation

Phase 4 is recommended for portfolio closure
following publication of this report and
the main README status update.

Outstanding limitations remain tracked and do
not imply that production deployment has been
authorized.

---

## 16. Transition to Phase 5

The next project phase is:

### Phase 5 — Vendor Lifecycle Management

Phase 5 will establish capabilities for:

- Third-party inventory management.
- Vendor onboarding.
- Service relationship management.
- Contractual governance.
- Continuous monitoring.
- Periodic reassessment.
- Event-driven reassessment.
- Vendor incident management.
- Fourth-party oversight.
- Concentration risk management.
- Contract renewal.
- Vendor termination and offboarding.
- Lifecycle status tracking.

Phase 5 will build upon the governance,
risk scoring, due diligence and risk
treatment capabilities established during
Phases 1 through 4.

---

## 17. Professional Competencies Demonstrated

This phase demonstrates practical application of:

- Enterprise third-party risk management.
- Governance program development.
- Vendor cybersecurity due diligence.
- SOC 1 and SOC 2 report evaluation.
- Evidence management.
- Risk treatment methodology.
- Findings and remediation governance.
- Risk acceptance and exception governance.
- Policy-as-code implementation.
- Python-based risk automation.
- Automated regression testing.
- CI/CD workflow integration.
- Root cause analysis.
- Defect remediation and retesting.
- Audit evidence traceability.
- Technical documentation.
- Program-level validation and reporting.

---

## 18. Conclusion

Phase 4 established an integrated due diligence
and risk treatment prototype supported by
structured governance documentation, synthetic
enterprise datasets and executable validation rules.

The successful execution of 54 Phase 4 automated
regression tests demonstrates repeatable validation
of selected implemented governance safeguards.

The resolution of the CI execution failure also
demonstrates a complete defect identification,
root cause investigation, corrective action and
retesting cycle.

The project now provides a foundation for
enterprise vendor lifecycle management and
broader GRC engineering automation.

Phase 4 is technically validated within its
defined prototype scope and is ready for
portfolio closure activities.

---

Prepared by:

**Motunrayo Bamiro, CISA**

Enterprise Governance, Risk and Compliance Engineering

Nexora Financial Group — Simulated Enterprise Portfolio

December 31, 2026
