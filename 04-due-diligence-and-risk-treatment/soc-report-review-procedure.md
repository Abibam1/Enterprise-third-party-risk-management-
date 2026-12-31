# Enterprise SOC Report Review Procedure

## Nexora Financial Group
### Enterprise Third-Party Risk Management Program

---

## 1. Document Control

| Attribute | Details |
|---|---|
| Document ID | NFG-TPRM-SOC-001 |
| Document Title | Enterprise SOC Report Review Procedure |
| Version | 1.0 |
| Prepared By | Motunrayo Bamiro, CISA |
| Document Owner | Enterprise Risk and Information Security |
| Executive Sponsor | Chief Information Security Officer |
| Effective Date | Pending Approval |
| Review Frequency | Annually |
| Document Status | Proposed |
| Approval Authority | Executive Risk Management Committee |
| Classification | Public - Simulated Professional Portfolio |

---

## 2. Executive Summary

Nexora Financial Group utilizes independent assurance reports as an important component of its enterprise third-party risk management program.

System and Organization Controls (SOC) reports provide assurance regarding specified controls within a service organization's defined system and reporting scope.

However, receipt of a SOC report does not independently establish that a third-party relationship presents acceptable risk.

This procedure establishes a consistent approach for evaluating report authenticity, auditor opinions, control coverage, testing results, complementary controls, subservice organizations, reporting-period gaps, and identified deficiencies.

Review conclusions shall support evidence-based control assessment, residual risk evaluation, remediation, and authorized risk treatment decisions.

---

## 3. Purpose

The objectives of this procedure are to:

- Standardize enterprise SOC report reviews.
- Evaluate independent assurance reliability.
- Determine whether report scope covers the contracted service.
- Evaluate control design and operating effectiveness.
- Identify control exceptions and material deficiencies.
- Identify complementary user entity controls.
- Evaluate relevant subservice organization dependencies.
- Identify assurance coverage gaps.
- Establish documented risk findings.
- Support remediation and risk treatment decisions.
- Maintain defensible assessment evidence.
- Enable structured GRC workflow automation.

---

## 4. Scope

This procedure applies to applicable prospective and existing third-party service relationships.

### In-Scope Report Types

- SOC 1 Type I.
- SOC 1 Type II.
- SOC 2 Type I.
- SOC 2 Type II.

### Applicable Assessment Activities

- New vendor onboarding.
- Periodic vendor reassessment.
- Material service changes.
- Contract renewal assessments.
- Event-driven assessments.
- Financial reporting control assessments.
- Cybersecurity assurance assessments.
- Remediation verification.
- Fourth-party risk assessments.

SOC 3 reports and other independent assurance documentation may provide supplemental information but shall not automatically replace the detailed evidence required for a service-specific assessment.

---

## 5. Governing Documentation

This procedure operates in conjunction with:

- [TPRM Policy](../02-policies-and-procedures/tprm-policy.md)
- [TPRM Operating Standard](../02-policies-and-procedures/tprm-operating-standard.md)
- [TPRM Operating Procedures](../02-policies-and-procedures/tprm-operating-procedures.md)
- [RACI Matrix](../02-policies-and-procedures/raci-matrix.md)
- [Delegation of Authority](../02-policies-and-procedures/delegation-of-authority.md)
- [Risk Acceptance Standard](../02-policies-and-procedures/risk-acceptance-standard.md)
- [Exception Management Procedure](../02-policies-and-procedures/exception-management-procedure.md)
- [Risk Assessment Methodology](../03-risk-methodology-and-classification/risk-assessment-methodology.md)
- [Control Effectiveness Model](../03-risk-methodology-and-classification/control-effectiveness-model.md)
- [Residual Risk Methodology](../03-risk-methodology-and-classification/residual-risk-methodology.md)
- [Vendor Due Diligence Framework](vendor-due-diligence-framework.md)
- [Due Diligence Requirements Matrix](due-diligence-requirements-matrix.csv)
- [Vendor Security Questionnaire](vendor-security-questionnaire.xlsx)

### Requirement Traceability

| Requirement | Reference |
|---|---|
| Independent assurance assessment | DDR-009 |
| SOC 1 report review | DDR-010 |
| SOC 2 report review | DDR-011 |
| Assurance reporting gap review | DDR-013 |
| Subservice assurance review | DDR-045 |
| Supporting evidence validation | DDR-058 |
| Control effectiveness evaluation | DDR-060 |
| Findings documentation | DDR-062 |
| Independent secondary review | DDR-066 |
| Mandatory enhanced review | DDR-067 |

---

## 6. SOC Report Classification

### 6.1 SOC 1

SOC 1 addresses service organization controls relevant to the financial reporting controls of organizations using those services.

Examples of potentially relevant services include:

- Payment processing.
- Financial transaction processing.
- Payroll administration.
- Fund administration.
- Financial clearing and settlement.
- Financial recordkeeping.
- Accounting system hosting.

The applicability determination shall be based on the actual service and its relationship to internal control over financial reporting (ICFR).

The Financial Controls or SOX function shall be consulted where applicable.

### 6.2 SOC 2

SOC 2 addresses controls within a defined service organization system against applicable Trust Services Criteria.

| Trust Services Category | Assessment Focus |
|---|---|
| Security | Protection against unauthorized access and other security risks |
| Availability | Availability of systems and services |
| Processing Integrity | Completeness, validity, accuracy, timeliness and authorization of processing |
| Confidentiality | Protection of designated confidential information |
| Privacy | Management and protection of personal information |

The reviewer shall determine which categories are included in the actual report.

Coverage of one category shall not be interpreted as assurance over all five categories.

### 6.3 Type I and Type II

| Report Type | Assurance Characteristics |
|---|---|
| Type I | System description and suitability of control design as of a specified date |
| Type II | System description and suitability of design and operating effectiveness throughout a specified period |

A Type I report does not provide period-based operating effectiveness assurance.

Additional evidence may therefore be necessary when relying on a Type I report.

SOC 1 and SOC 2 shall not be considered interchangeable.

---

## 7. Roles and Responsibilities

| Role | Responsibility |
|---|---|
| TPRM Analyst | Obtain reports, perform preliminary reviews and document conclusions |
| TPRM Program Lead | Oversee assessment quality and issue escalation |
| Information Security | Evaluate technical control coverage and security deficiencies |
| Financial Controls or SOX Function | Evaluate financial reporting relevance |
| Enterprise Risk Management | Provide independent risk challenge and methodology oversight |
| Business Owner | Confirm service usage and own applicable business risk |
| IAM | Evaluate applicable customer access control responsibilities |
| IT Operations | Evaluate applicable infrastructure and operational responsibilities |
| Business Continuity Management | Evaluate resilience and recovery-related controls |
| Privacy | Evaluate applicable privacy obligations |
| Regulatory Compliance | Evaluate applicable compliance implications |
| Legal | Evaluate contractual obligations and restrictions |
| Procurement | Coordinate vendor communication and assurance requests |
| Independent Reviewer | Perform required secondary assessment reviews |
| Delegated Risk Authority | Approve eligible risk treatment decisions |
| GRC Engineering | Maintain structured review and validation functionality |
| Internal Audit | Provide independent assurance without operational approval responsibilities |

All activities shall follow the applicable RACI Matrix and Delegation of Authority.

---

## 8. Report Selection and Assurance Requirements

Report requirements shall be determined based on:

- Vendor governance tier.
- Inherent risk exposure.
- Service criticality.
- Financial reporting relevance.
- Sensitive information processing.
- System and network access.
- Operational dependency.
- Applicable contractual obligations.
- Regulatory applicability.
- Material fourth-party dependencies.

### Proposed Assurance Preferences

| Governance Tier | Assurance Preference |
|---|---|
| Critical | Relevant Type II report preferred, with enhanced supporting evidence |
| High | Relevant Type II report preferred |
| Medium | Risk-proportionate independent assurance |
| Low | Targeted independent assurance where applicable |

Report unavailability shall not automatically result in vendor rejection or approval.

The reviewer shall determine whether alternative evidence can adequately address the applicable requirements.

Mandatory requirements and non-waivable obligations remain enforceable.

---

## 9. SOC Review Workflow

The SOC report review lifecycle consists of:

1. Determine report applicability.
2. Request independent assurance documentation.
3. Validate report authenticity and completeness.
4. Evaluate the auditor's opinion.
5. Review the management assertion.
6. Evaluate report scope.
7. Review reporting-period coverage.
8. Map relevant controls.
9. Evaluate test procedures and results.
10. Assess control exceptions.
11. Evaluate management responses.
12. Identify complementary user entity controls.
13. Evaluate subservice organizations.
14. Identify assurance gaps.
15. Establish control findings.
16. Update evidence confidence.
17. Evaluate residual risk implications.
18. Conduct required secondary review.
19. Document review conclusions.
20. Route outstanding risks for authorized decisions.

---

## 10. SOC-RP-001: Report Acquisition

### Responsible Party

TPRM Operations, with support from Procurement and the Business Owner.

### Procedure

1. Confirm the required SOC report type.
2. Identify the relevant legal entity and contracted service.
3. Request the most recent applicable report.
4. Request all necessary sections and supporting schedules.
5. Request bridge documentation where applicable.
6. Request relevant subservice organization assurance.
7. Record the date of receipt.
8. Assign a unique evidence identifier.
9. Store the report in an authorized repository.
10. Restrict access according to confidentiality requirements.

### Required Output

- Evidence register entry.
- Report receipt confirmation.
- Outstanding document requests.
- Assessment status update.

---

## 11. SOC-RP-002: Authenticity and Completeness

The reviewer shall evaluate:

- Service auditor identity.
- Auditor qualifications and authorization where appropriate.
- Report issuance date.
- Service organization legal name.
- Report type.
- Report period.
- Auditor signature or authentication.
- Management assertion.
- System description.
- Relevant control information.
- Test results for Type II reports.
- Distribution and use restrictions.
- Completeness of the received document.
- Evidence source and transmission method.

Reports with questionable authenticity or material missing information shall not receive unsupported assurance credit.

The reviewer shall seek clarification or obtain replacement documentation.

### Possible Evidence Statuses

| Status | Description |
|---|---|
| Verified | Authenticity and required completeness established |
| Pending Verification | Additional validation required |
| Incomplete | Required report sections are missing |
| Unreliable | Material authenticity or reliability concerns exist |
| Not Received | Required report remains outstanding |

---

## 12. SOC-RP-003: Auditor Opinion Review

The reviewer shall document the actual auditor opinion and its implications.

| Opinion | General Interpretation | Proposed TPRM Action |
|---|---|---|
| Unmodified | Auditor expresses a favorable conclusion within the stated scope | Continue detailed review |
| Qualified | Identified matter affects the opinion but is not pervasive | Assess affected controls and escalate material concerns |
| Adverse | Material and pervasive concerns undermine the stated assurance | Escalate and reassess reliance |
| Disclaimer | Auditor does not express an opinion | Do not rely on the report as favorable assurance |

The reviewer shall assess the basis for any modified opinion.

Required review considerations include:

- Nature of the modification.
- Affected systems and controls.
- Affected reporting period.
- Relevance to Nexora's contracted service.
- Materiality and pervasiveness.
- Alternative supporting evidence.
- Existing compensating controls.
- Required remediation or escalation.

An unmodified opinion does not establish that no control exceptions occurred.

A modified opinion does not replace service-specific risk evaluation.

---

## 13. SOC-RP-004: Management Assertion Review

The reviewer shall evaluate the service organization's assertion against the independent auditor's report.

Review considerations include:

- Identified service organization.
- System and service boundaries.
- Applicable control objectives or criteria.
- Reporting period.
- Management responsibilities.
- Relevant complementary controls.
- Relevant subservice organization assumptions.
- Material limitations.
- Consistency with the independent auditor's report.

Identified inconsistencies shall be documented and investigated.

Management assertions do not independently establish operating effectiveness.

---

## 14. SOC-RP-005: Scope and Service Coverage

The reviewer shall compare the SOC report scope with the actual service relationship.

### Required Scope Considerations

- Contracted legal entity.
- Product or service name.
- Relevant applications.
- Hosting environments.
- Data centers and geographic locations.
- Infrastructure components.
- Relevant business processes.
- Data processing activities.
- Personnel and supporting functions.
- Relevant technology platforms.
- Subservice organizations.
- Excluded systems and processes.

### Scope Determinations

| Determination | Description |
|---|---|
| Full Coverage | Relevant service and control environment adequately covered |
| Partial Coverage | Relevant service covered with material limitations |
| No Coverage | Relevant service falls outside the report scope |
| Pending | Coverage cannot yet be determined |

A report covering a parent organization shall not automatically establish assurance over all subsidiaries, products, or services.

Partial or missing coverage shall result in targeted evidence requests or documented findings as appropriate.

---

## 15. SOC-RP-006: Reporting-Period Assessment

The reviewer shall document:

- Reporting-period start date.
- Reporting-period end date.
- Report issuance date.
- Assessment review date.
- Relevant reliance period.
- Previous assurance period.
- Identified coverage gaps.
- Material subsequent events.

### Coverage Gap Calculation

For a Type II report:

Coverage Gap Days =
Maximum of zero and the number of calendar days between the report period end and the end of the required reliance period.

Any uncovered portion at the beginning of the required reliance period shall be evaluated separately.

Type I reports shall be treated as point-in-time evidence.

### Proposed Enterprise Gap Thresholds

| Coverage Gap | Review Requirement |
|---|---|
| 0-90 Days | Evaluate subsequent changes and applicable bridge documentation |
| 91-180 Days | Request bridge documentation and targeted supplemental evidence |
| More Than 180 Days | Escalate assurance limitations and seek updated independent evidence |

These thresholds are proposed internal risk management parameters.

They are not universal AICPA requirements or regulatory safe harbors.

More stringent applicable obligations shall take precedence.

### Example

Report period end: September 30, 2026.

Required reliance period end: December 31, 2026.

Coverage gap: 92 calendar days.

Proposed action: Request bridge documentation and targeted supplemental evidence.

---

## 16. SOC-RP-007: Bridge Letter Review

A bridge letter may provide management representations concerning events occurring after the SOC reporting period.

Reviewers shall evaluate:

- Issuing organization.
- Authorized management representative.
- Date of issuance.
- Period addressed.
- Material system changes.
- Material control changes.
- Security incidents.
- Identified deficiencies.
- Changes in subservice organizations.
- Remediation status.
- Relationship to the original SOC report.

A bridge letter shall not:

- Be treated as an independent audit opinion.
- Be treated as an extension of the auditor's testing period.
- Automatically establish operating effectiveness.
- Automatically close material control findings.
- Automatically remove mandatory gate failures.

Additional assurance evidence shall be requested when the remaining uncertainty is material.

---

## 17. SOC-RP-008: Control Coverage and Mapping

Relevant SOC controls shall be mapped to the enterprise control catalog and associated risk domains.

### Required Mapping Attributes

- Vendor identifier.
- Service identifier.
- Assessment identifier.
- SOC review identifier.
- Report control reference.
- Enterprise control identifier.
- Applicable risk domain.
- Report page or section reference.
- Control objective or criterion.
- Coverage determination.
- Reviewer rationale.

### Coverage Values

| Value | Interpretation |
|---|---|
| FULL | Requirement adequately addressed within the report scope |
| PARTIAL | Requirement addressed with material limitations |
| NONE | Requirement not addressed |
| PENDING | Additional evaluation required |
| PROPOSED_NA | Applicability exclusion proposed for authorized review |

The reviewer shall evaluate whether the mapped evidence supports the specific service relationship.

One SOC control may support multiple enterprise requirements where justified.

Duplicate mappings shall not result in unsupported mitigation credit.

---

## 18. SOC-RP-009: Control Testing Evaluation

For Type II reports, reviewers shall evaluate relevant test procedures and results.

### Review Considerations

- Control description.
- Control objective or applicable criterion.
- Control frequency.
- Nature of the auditor's testing.
- Period covered by the test.
- Population information where disclosed.
- Sample size where disclosed.
- Exceptions identified.
- Relevant testing limitations.
- Relevance to the contracted service.

### Proposed Testing Review Outcomes

| Outcome | Interpretation |
|---|---|
| No Exceptions Reported | No deviations reported for the relevant test |
| Exceptions Identified | One or more deviations reported |
| Design Concern | Control design may not adequately address the requirement |
| Limited Assurance | Available testing does not sufficiently support reliance |
| Not Tested | Relevant control was not subject to applicable testing |
| Pending Review | Additional evaluation required |

No exceptions reported does not mean that all transactions or control occurrences were examined.

The reviewer shall not extrapolate a sample exception rate to the full population without an appropriate basis.

---

## 19. SOC-RP-010: Control Exception Assessment

Each relevant reported exception shall be evaluated individually.

### Required Exception Attributes

- Exception identifier.
- SOC review identifier.
- Report control reference.
- Enterprise control identifier.
- Exception description.
- Affected period.
- Sample size, where available.
- Exception count, where available.
- Affected service or process.
- Relevant risk domain.
- Existing compensating controls.
- Management response.
- Potential business impact.
- Proposed finding severity.
- Reviewer determination.
- Related finding identifier.

### Exception Materiality Considerations

- Nature of the control failure.
- Sensitivity of affected information.
- Privileged access exposure.
- Financial reporting implications.
- Frequency and duration.
- Potential systemic impact.
- Recurrence across reporting periods.
- Regulatory implications.
- Service criticality.
- Reliability of compensating controls.

A small number of reported exceptions may still represent material risk.

Exception severity shall not be determined solely by the percentage of failed samples.

A SOC test exception is not automatically an approved enterprise policy exception.

---

## 20. SOC-RP-011: Management Response Evaluation

Management responses shall be reviewed for:

- Root cause explanation.
- Acknowledgment of the deficiency.
- Corrective action description.
- Accountable remediation owner.
- Proposed completion date.
- Implementation status.
- Supporting evidence.
- Recurrence prevention.
- Remaining risk exposure.

### Proposed Response Quality Ratings

| Rating | Description |
|---|---|
| Adequate | Clear response with appropriate corrective action and accountability |
| Partially Adequate | Response addresses the issue but contains material gaps |
| Inadequate | Response does not adequately address the deficiency |
| Not Provided | No management response is available |
| Pending | Additional evaluation required |

A management response stating that remediation is complete shall not independently establish verified closure.

Corrective action claims require appropriate supporting evidence.

---

## 21. SOC-RP-012: Complementary User Entity Controls

Complementary User Entity Controls (CUECs) identify controls assumed to be performed by organizations using the service.

Nexora shall evaluate which CUECs are applicable to its use of the service.

### Required Procedure

1. Extract applicable CUECs from the report.
2. Assign a unique CUEC record identifier.
3. Determine service-specific applicability.
4. Map the CUEC to an internal control.
5. Identify the accountable internal control owner.
6. Request implementation evidence.
7. Evaluate implementation and operating effectiveness.
8. Document the review conclusion.
9. Create findings for material internal control gaps.
10. Track remediation and required reassessment.

### Illustrative CUEC Mapping

| CUEC | Internal Owner | Example Evidence |
|---|---|---|
| Authorize vendor application access | Business Owner and IAM | Access approval records |
| Perform periodic access reviews | IAM | Completed access certification |
| Remove terminated user access | IAM | Termination workflow evidence |
| Configure customer MFA | Information Security and IAM | Configuration evidence |
| Review transaction reconciliation | Finance | Reconciliation records |
| Report identified security incidents | Security Operations | Incident reporting records |

Applicable CUECs remain Nexora's responsibility.

They shall not be treated as vendor controls or credited as implemented without supporting evidence.

---

## 22. SOC-RP-013: Subservice Organization Review

The reviewer shall identify material subservice organizations supporting the assessed service.

### Inclusive Method

Where relevant subservice organization controls are included within the report's description and examination scope, the reviewer shall evaluate the actual coverage and limitations.

### Carve-Out Method

Where relevant subservice organization controls are excluded from the examination scope, additional assessment may be required.

### Required Assessment Activities

- Identify the subservice organization.
- Identify the services provided.
- Determine materiality and business dependency.
- Identify relevant report exclusions.
- Evaluate vendor oversight controls.
- Evaluate complementary subservice organization controls.
- Request additional assurance where appropriate.
- Evaluate concentration and downstream dependencies.
- Document unresolved assurance gaps.

A favorable primary vendor SOC report shall not automatically establish assurance over carved-out subservice organization controls.

---

## 23. SOC-RP-014: Complementary Subservice Organization Controls

Complementary Subservice Organization Controls (CSOCs) shall be evaluated where identified and relevant.

### Required Record Attributes

- CSOC identifier.
- Primary vendor identifier.
- Service identifier.
- Subservice organization reference.
- Report reference.
- Relevant control description.
- Applicable enterprise control.
- Assurance coverage.
- Supporting evidence reference.
- Reviewer conclusion.
- Outstanding action.

The reviewer shall distinguish between:

- Controls operated by the primary service organization.
- Controls operated by a subservice organization.
- Controls expected to be operated by Nexora.

These responsibilities shall not be combined or assigned to the wrong organization.

---

## 24. SOC-RP-015: Evidence Confidence Assessment

SOC report evidence shall be evaluated using the established Phase 3 control effectiveness methodology.

| Confidence Level | Factor |
|---|---:|
| None | 0.00 |
| Low | 0.25 |
| Moderate | 0.50 |
| High | 0.75 |
| Strong | 1.00 |

Confidence determinations shall consider:

- Report authenticity.
- Auditor reliability.
- Report type.
- Service coverage.
- Reporting-period coverage.
- Relevance of tested controls.
- Identified exceptions.
- Complementary control dependencies.
- Subservice organization limitations.
- Supporting evidence.

A Type II report with an unmodified opinion shall not automatically receive a Strong evidence confidence rating for every control.

A Type I report alone shall not justify period-based operating effectiveness credit.

Confidence ratings shall follow the approved scoring configuration and require documented reviewer rationale.

---

## 25. SOC-RP-016: Findings and Risk Treatment

Material assurance limitations and control deficiencies shall be transferred into the enterprise findings management process.

### Potential Finding Categories

- Modified auditor opinion.
- Insufficient service scope.
- Missing independent assurance.
- Material reporting-period gap.
- Control design deficiency.
- Operating effectiveness deficiency.
- Unresolved control exception.
- Inadequate management response.
- Unimplemented applicable CUEC.
- Missing subservice organization assurance.
- Unverified remediation.
- Mandatory control gate failure.

### Established Remediation and Escalation Targets

| Severity | Remediation Target | Escalation |
|---|---|---|
| Critical | 15 Calendar Days | Immediately, no later than 24 hours |
| High | 30 Calendar Days | Within 2 Business Days |
| Medium | 90 Calendar Days | Within 5 Business Days |
| Low | 180 Calendar Days | Within 10 Business Days |

Remediation targets begin from the finding issuance date.

Escalation deadlines begin from the identification date or timestamp.

Original deadlines and overdue history shall be preserved.

Finding closure requires appropriate remediation evidence and authorized validation.

---

## 26. SOC-RP-017: Mandatory Governance Gate Evaluation

SOC report review results shall inform relevant mandatory governance gate determinations.

| Gate | Relevant Review Consideration |
|---|---|
| MCG-002 | Required assessment completeness |
| MCG-003 | Authorized sensitive information access |
| MCG-004 | Required privileged access MFA |
| MCG-005 | Restricted information protection |
| MCG-006 | Applicable incident notification obligations |
| MCG-007 | Material regulatory noncompliance |
| MCG-008 | Unresolved critical findings |
| MCG-009 | Critical-service resilience |

All twelve enterprise mandatory gates remain governed by the established operating standard.

SOC report evidence shall not independently satisfy unrelated mandatory gates.

A favorable auditor opinion shall not override a known mandatory control failure.

Non-waivable requirements shall not be overridden.

---

## 27. SOC-RP-018: Secondary Review

Secondary review coverage shall follow the established enterprise oversight requirements.

| Governance Tier | Minimum Coverage |
|---|---:|
| Critical | 100% |
| High | 100% |
| Medium | 20% |
| Low | 10% |

Mandatory enhanced review conditions shall receive the required independent review regardless of sampling percentages.

These include applicable mandatory control failures and material risk acceptance decisions.

The independent reviewer shall evaluate:

- Report authenticity.
- Scope and period determinations.
- Auditor opinion interpretation.
- Material control exceptions.
- Control mapping accuracy.
- Evidence confidence rationale.
- CUEC assignments.
- Subservice organization coverage.
- Findings severity.
- Mandatory gate outcomes.
- Risk treatment recommendations.

The reviewer shall not validate their own assessment work.

---

## 28. SOC-RP-019: Review Conclusion

The following proposed conclusions shall support structured review records.

| Conclusion | Description |
|---|---|
| Sufficient Assurance | Relevant assurance requirements adequately supported |
| Assurance with Limitations | Reliance subject to documented limitations |
| Insufficient Assurance | Available evidence does not adequately support reliance |
| Pending Additional Evidence | Material evidence requests remain outstanding |
| Not Applicable | Authorized determination that the review is not required |

These conclusions describe assurance sufficiency.

They do not constitute vendor approval, enterprise risk acceptance, or activation authorization.

### Required Review Summary

The final review record shall document:

- Report type and identification.
- Auditor opinion.
- Service coverage.
- Reporting-period coverage.
- Material control exceptions.
- Management response quality.
- Applicable CUECs.
- Relevant CSOCs.
- Subservice organization limitations.
- Evidence confidence.
- Findings and remediation requirements.
- Mandatory gate implications.
- Residual risk implications.
- Reviewer identity and completion date.
- Required independent review.
- Outstanding authorized risk decisions.

---

## 29. SOC-RP-020: Assessment Handoff

Following completion of the SOC review:

1. Update the evidence register.
2. Update relevant control assessment records.
3. Record applicable evidence confidence adjustments.
4. Create findings for identified deficiencies.
5. Assign CUECs to internal control owners.
6. Update fourth-party dependency records.
7. Recalculate relevant residual risk where justified.
8. Reevaluate applicable mandatory gates.
9. Route outstanding risk treatment decisions.
10. Schedule applicable reassessment activities.
11. Preserve the review record and supporting evidence.

SOC review completion does not independently authorize vendor activation.

Historical pilot assessment records shall not be overwritten.

---

## 30. Data Model and Record Traceability

The following proposed identifiers shall support future application integration.

| Record Type | Prefix |
|---|---|
| Vendor | VND |
| Service Relationship | SVC |
| Assessment | ASM |
| Evidence | EVD |
| SOC Review | SOCREV |
| SOC Test Exception | SOCTE |
| Complementary User Entity Control | CUEC |
| Complementary Subservice Organization Control | CSOC |
| Finding | FND |
| Remediation | REM |
| Quality Assurance Review | QA |

### Proposed Relationships

- One vendor may provide multiple services.
- One service may have multiple historical assessments.
- One assurance report may support multiple assessments.
- Each service-specific SOC review shall document its own coverage conclusions.
- One SOC review may contain multiple test exceptions.
- One SOC review may contain multiple CUECs.
- One SOC review may contain multiple CSOCs.
- Findings may reference multiple relevant evidence records.
- One finding may require multiple remediation actions.

Identifiers shall support traceability without requiring duplicate storage of restricted assurance documents.

---

## 31. GRC Engineering Requirements

| Requirement ID | Functional Requirement |
|---|---|
| SOC-FR-001 | Maintain unique SOC review identifiers |
| SOC-FR-002 | Associate reviews with service and assessment identifiers |
| SOC-FR-003 | Capture SOC report type and reporting period |
| SOC-FR-004 | Validate report date consistency |
| SOC-FR-005 | Calculate applicable assurance coverage gaps |
| SOC-FR-006 | Record auditor opinion and supporting rationale |
| SOC-FR-007 | Capture service coverage determinations |
| SOC-FR-008 | Maintain control mapping records |
| SOC-FR-009 | Record test exceptions and relevant management responses |
| SOC-FR-010 | Maintain CUEC ownership and verification records |
| SOC-FR-011 | Maintain CSOC and subservice organization records |
| SOC-FR-012 | Identify unresolved assurance limitations |
| SOC-FR-013 | Generate potential finding recommendations |
| SOC-FR-014 | Flag applicable mandatory gate concerns |
| SOC-FR-015 | Route required independent reviews |
| SOC-FR-016 | Prevent unsupported assurance conclusions |
| SOC-FR-017 | Preserve historical review and decision records |
| SOC-FR-018 | Generate structured SOC review reports |
| SOC-FR-019 | Prevent automated risk acceptance |
| SOC-FR-020 | Prevent automated vendor activation authorization |

These are proposed application requirements.

Implementation and automated test coverage shall be documented separately.

---

## 32. Proposed Quality Assurance Test Scenarios

| Test ID | Scenario | Expected Outcome |
|---|---|---|
| SOC-TC-001 | Required report not received | Assurance remains outstanding |
| SOC-TC-002 | Report authenticity cannot be verified | Unsupported assurance credit prevented |
| SOC-TC-003 | Report excludes contracted service | Scope deficiency identified |
| SOC-TC-004 | Type I report presented | Period-based operating assurance not inferred |
| SOC-TC-005 | Qualified auditor opinion | Review and escalation required |
| SOC-TC-006 | Unmodified opinion with test exceptions | Exceptions remain subject to review |
| SOC-TC-007 | Material assurance coverage gap | Supplemental evidence required |
| SOC-TC-008 | Bridge letter supplied without independent evidence | No automatic operating effectiveness credit |
| SOC-TC-009 | Applicable CUEC lacks internal owner | Internal control action required |
| SOC-TC-010 | Material carved-out subservice controls | Additional assurance evaluation required |
| SOC-TC-011 | Vendor claims remediation without evidence | Finding remains unverified |
| SOC-TC-012 | Required privileged MFA missing | MCG-004 remains unresolved |
| SOC-TC-013 | Reviewer attempts self-approval | Independent review requirement remains unsatisfied |
| SOC-TC-014 | All assurance requirements satisfied | No automatic activation authorization |
| SOC-TC-015 | Existing historical assessment is updated | Original assessment history preserved |

These scenarios represent proposed acceptance tests.

They have not yet been executed against a completed SOC review module.

---

## 33. Illustrative SOC Review Scenario

### Apex Cloud Solutions

This scenario extends the fictional Phase 3 pilot assessment.

### Existing Pilot Baseline

| Attribute | Result |
|---|---|
| Service | Enterprise Cloud Hosting |
| Service Identifier | SVC-000001 |
| Governance Tier | Critical |
| Inherent Risk Score | 80.70 |
| Residual Risk Score | 43.63 |
| Relevant Control | CTRL-004 |
| Mandatory Gate | MCG-004 |
| Activation Authorization | No |

### Hypothetical Supplemental Assurance

Assume the vendor subsequently provides a fictional SOC 2 Type II report with an unmodified opinion.

Assume the report contains an exception relating to privileged account MFA.

The report is assumed to cover the relevant hosting service.

These supplemental report attributes are illustrative and are not verified Phase 3 results.

### Proposed Review Determination

- Evaluate the relevant privileged access test procedures.
- Determine whether the reported exception affects Nexora's service.
- Obtain relevant account population information.
- Evaluate existing compensating controls.
- Review management's corrective action plan.
- Request evidence of MFA implementation.
- Maintain the relevant control deficiency until verified.
- Maintain the unresolved MCG-004 determination.
- Escalate according to the approved severity determination.
- Reevaluate residual risk following validated remediation.
- Require independent secondary review.
- Prevent unsupported vendor activation authorization.

An unmodified auditor opinion does not negate the existing privileged access control failure.

---

## 34. Program Performance Indicators

| Metric | Proposed Target |
|---|---:|
| Required SOC review completion | 100% before applicable assessment finalization |
| Required Critical vendor secondary reviews | 100% |
| Required High vendor secondary reviews | 100% |
| Applicable CUECs assigned to owners | 100% |
| Material SOC deficiencies documented | 100% |
| Timely Critical finding escalation | 100% |
| Unauthorized risk approvals | 0 |
| Unauthorized vendor activations | 0 |

Additional operational reporting should include:

- SOC reports received by report type.
- Outstanding required reports.
- Reports with modified opinions.
- Reports with material scope limitations.
- Reports with outstanding coverage gaps.
- Material control exceptions.
- Unresolved CUECs.
- Outstanding subservice assurance.
- Overdue remediation activities.
- Average SOC review completion time.

All metrics shall include documented denominators, reporting periods, and data quality limitations.

These are proposed performance targets rather than achieved outcomes.

---

## 35. Evidence Protection and Retention

SOC reports may contain confidential or restricted-use information.

Reports shall be maintained in approved repositories with appropriate access restrictions.

Required protections include:

- Role-based access.
- Authorized distribution.
- Secure transmission.
- Evidence integrity.
- Version control.
- Retention in accordance with approved requirements.
- Appropriate disposal.
- Documented access and review history.

No actual restricted-use SOC reports shall be uploaded to this public portfolio repository.

Only original fictional examples, synthetic metadata, and simulated review results shall be used.

---

## 36. Professional Reference Materials

The procedure is informed by the following professional guidance:

- AICPA System and Organization Controls Suite of Services.
- AICPA SOC 1 reporting guidance.
- AICPA SOC 2 reporting guidance.
- Applicable AICPA attestation standards.
- Applicable Trust Services Criteria.

Public reference links:

- [AICPA SOC 1 Resources](https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-1)
- [AICPA SOC Suite of Services](https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services)

The procedure is an internal simulated TPRM design.

It does not reproduce proprietary professional guidance or constitute an independent auditor's examination.

---

## 37. Review and Maintenance

This procedure shall be reviewed:

- At least annually.
- Following material changes in professional assurance standards.
- Following material regulatory changes.
- Following significant vendor security incidents.
- Following material control assurance failures.
- Following significant quality assurance findings.
- Following changes to the enterprise risk methodology.

Material procedure or application logic changes require documented review, version control, applicable authorization, and regression testing.

---

## 38. Approval Record

| Role | Approval Responsibility | Status |
|---|---|---|
| TPRM Program Lead | Procedure development | Proposed |
| Information Security | Technical review | Pending |
| Financial Controls | Financial reporting relevance review | Pending |
| Enterprise Risk Management | Risk methodology review | Pending |
| Legal and Regulatory Compliance | Applicable obligations review | Pending |
| Executive Risk Management Committee | Governance approval | Pending |

No actual corporate approval has been granted.

---

## 39. Document Revision History

| Version | Date | Description | Author |
|---|---|---|---|
| 1.0 | December 31, 2026 | Initial Enterprise SOC Report Review Procedure | Motunrayo Bamiro |

---

## Disclaimer

This procedure forms part of an independent professional cybersecurity governance, risk management, compliance, and GRC engineering portfolio.

Nexora Financial Group and all associated vendor relationships, assessments, findings, and illustrative assurance scenarios are fictional.

No actual confidential SOC reports, proprietary employer documentation, customer information, or production assessment records are included.

This procedure does not constitute an independent SOC examination, regulatory certification, or actual enterprise risk authorization.

---

**Developed by Motunrayo Bamiro, CISA**

Cybersecurity Governance | Enterprise Risk Management |
Third-Party Risk Management | Security Assurance | GRC Engineering
