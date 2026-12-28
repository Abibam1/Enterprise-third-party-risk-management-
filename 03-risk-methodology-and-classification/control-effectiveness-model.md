# Nexora Financial Group
## Enterprise Third-Party Control Effectiveness Model

---

## 1. Document Control

| Attribute | Details |
|---|---|
| Document ID | NFG-TPRM-CEM-001 |
| Document Title | Enterprise Third-Party Control Effectiveness Model |
| Organization | Nexora Financial Group |
| Document Owner | Enterprise Risk and Information Security |
| Process Owner | TPRM Program Lead |
| Author | Motunrayo Bamiro, CISA |
| Executive Sponsor | Chief Information Security Officer |
| Approval Authority | Executive Risk Management Committee |
| Version | 1.0 |
| Status | Proposed - Pending Approval and Validation |
| Effective Date | Upon Authorized Approval |
| Review Frequency | Annually or Upon Material Change |
| Classification | Public - Simulated Portfolio |

### Related Documents

- [Risk Assessment Methodology](risk-assessment-methodology.md)
- [Vendor Inventory Data Dictionary](vendor-inventory-data-dictionary.md)
- [Synthetic Vendor Inventory](vendor-inventory.csv)
- [Inherent Risk Questionnaire](inherent-risk-questionnaire.csv)
- [Vendor Criticality Model](vendor-criticality-model.md)
- [Risk Scoring Configuration](risk-scoring-config.yaml)
- [Enterprise TPRM Policy](../02-policies-and-procedures/tprm-policy.md)
- [TPRM Operating Standard](../02-policies-and-procedures/tprm-operating-standard.md)
- [TPRM Operating Procedures](../02-policies-and-procedures/tprm-operating-procedures.md)
- [Risk Acceptance Standard](../02-policies-and-procedures/risk-acceptance-standard.md)
- [Exception Management Procedure](../02-policies-and-procedures/exception-management-procedure.md)

## 2. Purpose

This model establishes a standardized methodology for evaluating the design, implementation, operating effectiveness, and supporting evidence of third-party controls.

The methodology provides quantitative inputs for residual risk calculations while preserving professional judgment, assessment uncertainty, mandatory control requirements, and independent review.

The model shall support consistent security due diligence, assurance report reviews, control assessments, findings management, and automated risk evaluation.

## 3. Objectives

- Establish consistent control effectiveness assessment criteria.
- Evaluate control design and implementation independently.
- Evaluate operating effectiveness using appropriate evidence.
- Establish evidence confidence classifications.
- Prevent unsupported vendor assertions from receiving excessive risk reduction credit.
- Identify control deficiencies and mandatory control failures.
- Support SOC 1 and SOC 2 report evaluation.
- Evaluate compensating controls.
- Calculate evidence-adjusted control effectiveness.
- Establish risk-domain control effectiveness scores.
- Support reproducible residual risk calculations.
- Maintain traceable assessment conclusions.
- Enable automated validation and testing.

## 4. Scope

This methodology applies to controls evaluated across all in-scope third-party service relationships.

Applicable assessment areas include:

- Information security governance.
- Identity and access management.
- Privileged access management.
- Data protection and encryption.
- Vulnerability management.
- Security monitoring and logging.
- Incident response.
- Network security.
- Change management.
- Software development security.
- Cloud security.
- Privacy and data protection.
- Business continuity.
- Disaster recovery.
- Operational resilience.
- Fourth-party risk management.
- Artificial intelligence governance.
- Physical and environmental security.
- Regulatory compliance.
- Contractual security.

Control applicability shall be determined at the service relationship level.

## 5. Control Assessment Principles

| ID | Requirement |
|---|---|
| CEM-001 | Controls shall be evaluated against documented control objectives. |
| CEM-002 | Control applicability shall reflect the assessed service scope. |
| CEM-003 | Control design, implementation, and operating effectiveness shall be evaluated separately. |
| CEM-004 | Control conclusions shall be supported by relevant evidence. |
| CEM-005 | Unsupported assertions shall not receive unsupported effectiveness credit. |
| CEM-006 | Unimplemented controls shall receive zero effectiveness credit. |
| CEM-007 | Future remediation commitments shall not be treated as implemented controls. |
| CEM-008 | Mandatory control failures shall remain separately visible. |
| CEM-009 | Approved exceptions shall not be represented as effective control implementation. |
| CEM-010 | Control effectiveness shall not reduce inherent risk. |
| CEM-011 | Evidence limitations shall remain traceable. |
| CEM-012 | Material control deficiencies shall be recorded and escalated. |
| CEM-013 | Control assessment results shall be reproducible. |
| CEM-014 | Material assessment decisions shall receive applicable independent review. |
| CEM-015 | Control effectiveness calculations shall use controlled configuration. |

## 6. Key Definitions

| Term | Definition |
|---|---|
| Control Objective | Intended outcome of a security, operational, or governance control. |
| Control Design | Appropriateness of the control in addressing the identified risk. |
| Control Implementation | Extent to which the control has been deployed across the applicable scope. |
| Operating Effectiveness | Extent to which the control operates consistently as intended. |
| Evidence Confidence | Degree of confidence supported by available assessment evidence. |
| Control Deficiency | Weakness in control design, implementation, or operation. |
| Compensating Control | Alternative safeguard addressing an identified control deficiency. |
| Mandatory Control | Control or governance requirement subject to separate mandatory evaluation. |
| Control Applicability | Determination of whether a control is relevant to the assessed service. |
| Adjusted Effectiveness | Control effectiveness after applying the evidence confidence factor. |
| Assurance Evidence | Information supporting a control assessment conclusion. |
| Assessment Uncertainty | Limitations affecting confidence in an assessment result. |

## 7. Control Assessment Architecture

```mermaid
flowchart TD
    A[Identify Applicable Controls] --> B[Collect Supporting Evidence]
    B --> C[Evaluate Control Design]
    B --> D[Evaluate Control Implementation]
    B --> E[Evaluate Operating Effectiveness]
    C --> F[Calculate Raw Control Effectiveness]
    D --> F
    E --> F
    F --> G[Evaluate Evidence Confidence]
    G --> H[Calculate Adjusted Control Effectiveness]
    H --> I[Aggregate Controls by Risk Domain]
    I --> J[Residual Risk Calculation]
    B --> K[Evaluate Control Deficiencies]
    K --> L[Mandatory Control Gate Evaluation]
    K --> M[Findings and Remediation]
    J --> N[Independent Assessment Review]
    L --> N
    M --> N
    N --> O[Risk Treatment Recommendation]
```

This architecture represents the proposed target assessment process.

The calculation engine shall not independently authorize risk acceptance, policy exceptions, or vendor activation.

## 8. Control Catalog Requirements

### CEM-016 - Standardized Control Catalog

Each control shall contain:

- Unique control identifier.
- Control name.
- Control objective.
- Control description.
- Associated risk domains.
- Applicable vendor categories.
- Service applicability criteria.
- Required evidence.
- Mandatory control designation where applicable.
- Associated mandatory gate identifier where applicable.
- Relative control weight within each applicable risk domain.
- Assessment scoring criteria.
- Control catalog version.

The baseline control identifiers shall follow the TPRM Operating Standard.

The existing CTRL-001 through CTRL-024 catalog shall remain authoritative until an approved catalog revision is established.

New control identifiers shall not silently replace existing identifiers.

### Illustrative Control Record

| Attribute | Illustrative Value |
|---|---|
| Control ID | CTRL-004 |
| Control Name | Privileged Access MFA |
| Risk Domain | Cybersecurity |
| Control Objective | Protect applicable privileged authentication |
| Applicability | Service requires applicable privileged access |
| Mandatory Gate | MCG-004 |
| Evidence | Configuration evidence and authentication test results |
| Assessment Dimensions | Design, implementation, operating effectiveness |

Additional control-to-domain mappings and relative weights shall be established in a controlled control catalog before full domain-level implementation.

## 9. Control Applicability

### CEM-017 - Applicability Evaluation

Control applicability shall consider:

- Vendor service scope.
- Information classification.
- Personal information processing.
- Restricted information access.
- Network connectivity.
- Privileged access.
- Cloud service usage.
- Artificial intelligence functionality.
- Critical business dependencies.
- Fourth-party dependencies.
- Regulatory applicability.
- Contractual requirements.
- Technology architecture.
- Shared responsibility arrangements.

### Applicability Outcomes

| Outcome | Treatment |
|---|---|
| Applicable | Include in assessment and applicable calculations. |
| Not Applicable | Exclude only after documented rationale and required review. |
| Unknown | Require additional information and prevent unsupported final conclusions. |

A control shall not be classified as Not Applicable merely because the vendor has not implemented it.

## 10. Control Effectiveness Rating Scale

### CEM-018 - Rating Factors

| Rating | Factor |
|---|---:|
| Ineffective | 0.00 |
| Weak | 0.25 |
| Partially Effective | 0.50 |
| Largely Effective | 0.75 |
| Effective | 1.00 |

These factors shall be applied to the individual control assessment dimensions.

The controlled YAML configuration shall provide the authoritative executable factors.

These values represent proposed quantitative modeling decisions rather than statistically measured probabilities of control success.

## 11. Control Assessment Dimensions

### CEM-019 - Weighted Assessment Model

| Assessment Dimension | Weight |
|---|---:|
| Control Design | 25% |
| Control Implementation | 35% |
| Operating Effectiveness | 40% |
| Total | 100% |

Operating effectiveness receives the highest proposed weight because an appropriately designed and implemented control may still fail to operate consistently.

Implementation receives greater weight than design because documented intentions alone do not establish effective protection.

The weights shall be validated through scenario testing and professional review.

## 12. Control Design Evaluation

### CEM-020 - Design Effectiveness

Assessment question:

Is the control appropriately designed to achieve its stated objective and address the applicable risk?

| Rating | Factor | Evaluation Criteria |
|---|---:|---|
| Ineffective | 0.00 | No appropriate control design exists. |
| Weak | 0.25 | Design exists but contains substantial deficiencies. |
| Partially Effective | 0.50 | Design addresses some relevant risks but contains meaningful gaps. |
| Largely Effective | 0.75 | Design generally addresses the control objective with limited deficiencies. |
| Effective | 1.00 | Design adequately addresses the applicable control objective and service scope. |

Supporting evidence may include:

- Security policies.
- Technical architecture.
- Control descriptions.
- Process documentation.
- Configuration standards.
- Control ownership records.
- Risk assessment documentation.

The existence of a documented policy shall not independently establish effective control design.

## 13. Control Implementation Evaluation

### CEM-021 - Implementation Effectiveness

Assessment question:

Has the control been implemented across the applicable service environment?

| Rating | Factor | Evaluation Criteria |
|---|---:|---|
| Ineffective | 0.00 | Control is not implemented. |
| Weak | 0.25 | Implementation is limited to a small portion of the applicable scope. |
| Partially Effective | 0.50 | Control is implemented across part of the scope with meaningful gaps. |
| Largely Effective | 0.75 | Control is implemented across most applicable areas with limited gaps. |
| Effective | 1.00 | Control is implemented throughout the relevant service scope. |

Supporting evidence may include:

- System configuration records.
- Technical implementation evidence.
- Access control configurations.
- Deployment records.
- System inventories.
- Security architecture diagrams.
- Configuration validation results.

Planned implementation shall not receive current implementation credit.

## 14. Operating Effectiveness Evaluation

### CEM-022 - Operating Effectiveness

Assessment question:

Does the implemented control consistently operate as intended over a relevant assessment period?

| Rating | Factor | Evaluation Criteria |
|---|---:|---|
| Ineffective | 0.00 | Control does not operate or evidence demonstrates material failure. |
| Weak | 0.25 | Operation is inconsistent with substantial deficiencies. |
| Partially Effective | 0.50 | Control operates but meaningful exceptions remain. |
| Largely Effective | 0.75 | Control generally operates as intended with limited exceptions. |
| Effective | 1.00 | Sufficient evidence supports consistent operation across the relevant scope and period. |

Supporting evidence may include:

- Control testing results.
- SOC Type 2 testing evidence.
- System-generated logs.
- Access review records.
- Incident response exercise results.
- Vulnerability remediation records.
- Recovery testing results.
- Independent assessment results.

A control's implementation at a single point in time does not necessarily establish sustained operating effectiveness.

## 15. Control Status Model

### CEM-023 - Implementation and Assessment Status

| Stored Status | Assessment Treatment |
|---|---|
| implemented | Evaluate documented effectiveness dimensions. |
| partially_implemented | Evaluate verified implementation and remaining deficiencies. |
| not_implemented | Assign zero overall effectiveness credit. |
| unverified | Assign zero overall effectiveness credit. |
| not_assessed | Assign zero preliminary credit and flag incomplete assessment. |
| not_applicable | Exclude only following justified and reviewed non-applicability. |

Material applicable controls that remain unassessed shall prevent final assessment completion.

A status of implemented shall not automatically establish full effectiveness.

Control status, effectiveness rating, evidence confidence, and exception authorization shall remain separate data elements.

## 16. Raw Control Effectiveness Calculation

### CEM-024 - Weighted Dimension Formula

Raw Control Effectiveness =
(Design Factor x 0.25)
+ (Implementation Factor x 0.35)
+ (Operating Effectiveness Factor x 0.40)

All dimension factors shall remain between zero and one.

The resulting raw effectiveness factor shall remain between zero and one.

### Worked Example

| Assessment Dimension | Factor | Weight | Contribution |
|---|---:|---:|---:|
| Design | 1.00 | 0.25 | 0.2500 |
| Implementation | 0.75 | 0.35 | 0.2625 |
| Operating Effectiveness | 0.50 | 0.40 | 0.2000 |
| Total | | 1.00 | 0.7125 |

Raw Control Effectiveness = 0.7125

Raw Control Effectiveness Percentage = 71.25%

Where a control is confirmed as not implemented, the overall effectiveness shall equal zero regardless of its design score.

## 17. Evidence Evaluation Principles

### CEM-025 - Evidence Quality Criteria

Evidence shall be evaluated according to:

| Criterion | Evaluation Focus |
|---|---|
| Relevance | Whether evidence addresses the specific control objective. |
| Reliability | Whether evidence originates from a trustworthy source. |
| Completeness | Whether the required information is sufficiently represented. |
| Recency | Whether evidence remains relevant to the assessment period. |
| Independence | Whether evidence includes appropriate independent assurance. |
| Service Scope | Whether evidence covers the assessed service and environment. |
| Exceptions | Whether identified deficiencies affect the control conclusion. |
| Validation | Whether assertions are supported by appropriate verification. |

Evidence quantity shall not independently establish evidence quality.

Multiple documents containing the same unsupported assertion shall not receive duplicate assurance credit.

## 18. Evidence Confidence Rating

### CEM-026 - Evidence Confidence Factors

| Confidence Level | Factor | Evaluation Criteria |
|---|---:|---|
| None | 0.00 | No reliable evidence supports the control conclusion. |
| Low | 0.25 | Limited evidence or uncorroborated vendor assertions. |
| Moderate | 0.50 | Relevant evidence exists but contains meaningful scope, coverage, or validation limitations. |
| High | 0.75 | Substantial reliable evidence supports the conclusion with limited uncertainty. |
| Strong | 1.00 | Sufficient reliable and appropriately validated evidence supports the specific control conclusion. |

Evidence confidence shall be assigned at the applicable control level.

No evidence type shall automatically receive the maximum confidence factor.

A vendor's certification or assurance report shall not automatically establish that every applicable control is effective.

## 19. Evidence Types and Assessment Considerations

| Evidence Type | Primary Assessment Consideration |
|---|---|
| SOC 1 Type 1 | Relevant financial reporting control design at a specified date. |
| SOC 1 Type 2 | Relevant financial reporting control design and operating effectiveness over a period. |
| SOC 2 Type 1 | Relevant control design against applicable Trust Services Criteria at a specified date. |
| SOC 2 Type 2 | Relevant control design and operating effectiveness over a period. |
| ISO 27001 Certificate | Certification validity, applicable scope, and relevance to the service. |
| SIG Questionnaire | Vendor control assertions and supporting evidence requirements. |
| Penetration Test Summary | Test scope, identified weaknesses, and remediation status. |
| Security Policy | Documented control requirements and design information. |
| Configuration Evidence | Implementation of relevant technical controls. |
| Access Review Records | Operation of applicable access governance controls. |
| Disaster Recovery Test | Recovery capability and exercise results. |
| Business Continuity Plan | Design and documentation of continuity arrangements. |
| Contractual Evidence | Relevant enforceable obligations and commitments. |
| System Logs | Evidence of relevant control operation during the assessment period. |
| Bridge Letter | Management representation concerning changes after an assurance report period. |

Evidence shall be evaluated for its specific purpose.

A penetration test does not establish the effectiveness of every security control.

An ISO certificate does not independently establish compliance with all enterprise requirements.

A bridge letter shall not automatically extend independent auditor assurance beyond the original report period.

## 20. SOC Report Assessment Requirements

### CEM-027 - Assurance Report Evaluation

SOC report reviews shall evaluate:

1. Report type.
2. Service organization identity.
3. Independent service auditor.
4. Auditor opinion.
5. Report date and examination period.
6. Description of the service organization system.
7. Relevance to the assessed service.
8. Applicable control objectives or Trust Services Criteria.
9. Control design descriptions.
10. Operating effectiveness testing where applicable.
11. Identified testing exceptions.
12. Management responses.
13. Complementary User Entity Controls.
14. Complementary Subservice Organization Controls where applicable.
15. Subservice organization treatment.
16. Carve-out and inclusive reporting methods.
17. Changes affecting the assessed service.
18. Evidence coverage gaps.
19. Additional assurance requirements.
20. Overall assessment conclusion.

SOC 1 reports shall be evaluated according to their relevance to internal control over financial reporting.

SOC 2 reports shall be evaluated according to applicable security and other covered Trust Services Criteria.

Detailed SOC review procedures shall be developed during Phase 4.

## 21. SOC Auditor Opinion Evaluation

| Opinion | Assessment Treatment |
|---|---|
| Unmodified | Evaluate relevant scope, testing results, exceptions, and remaining obligations. |
| Qualified | Evaluate the specific matter causing qualification and its impact on applicable controls. |
| Adverse | Escalate material assurance concerns and obtain additional evaluation. |
| Disclaimer | Identify assurance limitations and determine alternative evidence requirements. |

An unmodified opinion shall not automatically establish that no testing exceptions exist.

A modified opinion shall not automatically determine every individual control rating.

Control-level conclusions shall consider the nature, scope, and significance of the identified matter.

## 22. SOC Testing Exceptions

### CEM-028 - Exception Evaluation

SOC testing exceptions shall be evaluated for:

- Affected control objective.
- Nature of the deviation.
- Number and significance of observed exceptions.
- Relevant tested population.
- Sampling limitations.
- Duration of the deficiency.
- Applicability to the assessed service.
- Potential business impact.
- Management explanation.
- Remediation activities.
- Supporting corrective evidence.
- Remaining residual exposure.

A management response shall not independently establish verified remediation.

Testing exception severity shall not be determined solely by the number of observed exceptions.

Material deficiencies shall be recorded in the findings register and escalated according to the operating standard.

## 23. Complementary User Entity Controls

### CEM-029 - CUEC Evaluation

Complementary User Entity Controls shall be evaluated to determine the responsibilities assigned to Nexora Financial Group as a customer of the service organization.

The assessment shall:

1. Identify applicable CUECs.
2. Determine their relevance to the assessed service.
3. Assign accountable internal control owners.
4. Evaluate required customer-side implementation.
5. Obtain supporting evidence.
6. Identify deficiencies.
7. Establish corrective actions.
8. Consider the resulting residual risk exposure.

A vendor shall not receive full mitigation credit for a shared control objective where its effectiveness depends on a material customer-side control that has not been implemented.

The assessment shall preserve the distinction between vendor control responsibilities and internal control responsibilities.

## 24. Subservice Organization and Fourth-Party Controls

### CEM-030 - Shared Assurance Responsibilities

The assessor shall evaluate:

- Identified subservice organizations.
- Material services performed by subcontractors.
- Applicable control responsibilities.
- Relevant complementary subservice organization controls.
- Inclusive or carve-out treatment.
- Available fourth-party assurance evidence.
- Vendor oversight of material subcontractors.
- Concentration and operational dependencies.

Controls excluded from a vendor's assurance report shall not be treated as independently tested solely because the primary vendor received an unmodified opinion.

Where material fourth-party assurance remains unavailable, the limitation shall be documented and evaluated.

## 25. Evidence Recency and Coverage Gaps

### CEM-031 - Evidence Currency

The assessor shall evaluate:

- Evidence issuance date.
- Assessment date.
- Relevant coverage period.
- Changes following the evidence period.
- Significant incidents.
- Technology changes.
- Service scope changes.
- Identified control deficiencies.
- Applicable tier-based assurance requirements.

Where evidence coverage is insufficient, supplemental assurance shall be obtained where appropriate.

A bridge letter, management assertion, or updated questionnaire may support evaluation of intervening changes but shall not be treated as independent testing for an uncovered period.

Evidence expiration and recency requirements shall be risk-based.

A universal evidence age threshold shall not be assumed without an approved requirement.

## 26. Evidence-Adjusted Effectiveness Calculation

### CEM-032 - Confidence Adjustment Formula

Evidence-Adjusted Control Effectiveness =
Raw Control Effectiveness x Evidence Confidence Factor

The confidence adjustment shall reduce or preserve the raw effectiveness score.

It shall not increase the score above raw control effectiveness.

### Worked Example

Raw Control Effectiveness = 0.7125

Evidence Confidence Factor = 0.75

Adjusted Control Effectiveness = 0.7125 x 0.75

Adjusted Control Effectiveness = 0.534375

Displayed Effectiveness = 53.44%

The unrounded result shall remain available for downstream calculations.

An evidence confidence factor of zero shall result in zero adjusted effectiveness.

## 27. Risk Domain Control Mapping

### CEM-033 - Control-to-Domain Relationships

Controls shall be mapped to relevant risk domains based on their control objectives.

| Risk Domain | Illustrative Control Areas |
|---|---|
| Cybersecurity | Access management, vulnerability management, logging, incident response |
| Data Privacy | Data protection, retention, privacy governance, access restrictions |
| Operational | Process controls, service monitoring, operational governance |
| Regulatory Compliance | Regulatory oversight, compliance monitoring, reporting |
| Information Technology | Change management, configuration management, technology governance |
| Business Continuity | Continuity planning, recovery testing, backup and recovery |
| Financial | Financial oversight, financial reporting controls, viability monitoring |
| Contractual | Contractual review, service obligations, security provisions |
| Fourth-Party | Subcontractor due diligence, dependency oversight |
| Concentration | Dependency mapping, contingency planning, diversification |
| Artificial Intelligence | AI governance, authorized use, model and data oversight |
| Reputational | Incident communication, relevant governance and conduct controls |

The table describes conceptual control areas.

It does not create new baseline control identifiers or executable control weights.

A controlled mapping catalog shall establish specific control identifiers, risk domain references, applicability rules, and relative weights.

## 28. Domain Control Effectiveness

### CEM-034 - Weighted Control Aggregation

Domain Control Effectiveness =
Sum of (Adjusted Control Effectiveness x Applicable Control Weight)
/
Sum of Applicable Control Weights

Applicable control weights shall be positive.

Weights shall be normalized within the relevant risk domain.

Approved non-applicable controls shall be excluded from the applicable weight denominator.

Unassessed applicable controls shall not be silently excluded.

### Illustrative Domain Calculation

| Illustrative Control | Relative Weight | Adjusted Effectiveness | Contribution |
|---|---:|---:|---:|
| Access Management | 40% | 0.75 | 0.300 |
| Security Monitoring | 30% | 0.60 | 0.180 |
| Vulnerability Management | 20% | 0.50 | 0.100 |
| Incident Response | 10% | 0.25 | 0.025 |
| Total | 100% | | 0.605 |

Calculated Domain Control Effectiveness = 0.605

Displayed Domain Control Effectiveness = 60.50%

The example uses illustrative control weights for demonstrating the calculation.

These weights are not approved control catalog parameters.

## 29. Missing Controls and Assessment Uncertainty

### CEM-035 - Conservative Assessment Treatment

Where applicable controls remain unassessed:

- Missing controls shall remain visible.
- Unsupported effectiveness credit shall not be assigned.
- Preliminary calculations may use zero credit where appropriate.
- Material missing evaluations shall prevent finalization.
- Evidence requests shall be tracked.
- Assessment uncertainty shall be documented.

Where an applicable risk domain has no valid control mappings, the application shall not silently assign full control effectiveness.

The missing mapping shall be reported as a configuration or assessment limitation.

Final assessment issuance shall require resolution or an explicitly permitted and documented governance treatment.

## 30. Compensating Control Evaluation

### CEM-036 - Alternative Safeguards

Compensating controls shall be evaluated against the same relevant control assessment dimensions.

Evaluation shall consider:

- Original control deficiency.
- Intended control objective.
- Alternative safeguard design.
- Verified implementation.
- Operating effectiveness.
- Supporting evidence.
- Scope and limitations.
- Remaining risk exposure.
- Monitoring requirements.
- Required authorization.

Compensating controls shall receive effectiveness credit only where their contribution is documented and supported.

The same mitigation shall not receive duplicate credit through overlapping control records.

The original control deficiency shall remain visible.

Compensating controls shall not automatically satisfy non-waivable mandatory requirements.

## 31. Mandatory Control Evaluation

### CEM-037 - Independent Gate Assessment

Mandatory control requirements shall remain subject to the TPRM Operating Standard and controlled risk scoring configuration.

### Illustrative Scenario

| Attribute | Result |
|---|---|
| Vendor | Apex Cloud Solutions |
| Control | CTRL-004 |
| Control Requirement | Applicable Privileged Access MFA |
| Control Status | Not Implemented |
| Raw Effectiveness | 0.00 |
| Adjusted Effectiveness | 0.00 |
| Mandatory Gate | MCG-004 |
| Gate Outcome | Failed |
| Activation Eligibility | Blocked pending permissible resolution |

An overall high control effectiveness score shall not eliminate a mandatory control failure.

Where a valid exception is explicitly permitted and authorized, its governance record shall remain separate from the original control effectiveness result.

## 32. Control Deficiency and Findings Management

### CEM-038 - Findings Identification

Assessment personnel shall document material deficiencies resulting from:

- Inadequate control design.
- Incomplete implementation.
- Ineffective control operation.
- Insufficient assurance.
- Material testing exceptions.
- Unsatisfied complementary controls.
- Material fourth-party assurance gaps.
- Mandatory control failures.
- Unsupported remediation claims.

Finding severity shall consider the actual risk exposure and business impact.

A numerical control effectiveness score shall not independently establish finding severity.

Findings shall be assigned accountable owners and tracked through remediation or authorized risk treatment.

### Remediation Targets

| Finding Severity | Target Calendar Days |
|---|---:|
| Critical | 15 |
| High | 30 |
| Medium | 90 |
| Low | 180 |

These deadlines shall follow the TPRM Operating Standard and authoritative YAML configuration.

Risk acceptance shall not constitute verified remediation.

## 33. Residual Risk Integration

### CEM-039 - Domain-Level Risk Reduction

Evidence-adjusted domain control effectiveness shall provide an input to the residual risk methodology.

Residual Domain Score =
Normalized Inherent Domain Score
x (1 - (Domain Control Effectiveness x Maximum Mitigation Factor))

The proposed maximum mitigation factor is 0.80.

### Worked Example

Normalized Inherent Domain Score = 100

Domain Control Effectiveness = 0.605

Maximum Mitigation Factor = 0.80

Residual Domain Score =
100 x (1 - (0.605 x 0.80))

Residual Domain Score = 51.60

Calculated Domain Residual Risk Rating = Medium

Mandatory control gates and applicable governed risk floors shall remain subject to separate evaluation.

The complete residual risk methodology shall establish aggregate risk calculations and governance safeguards.

## 34. Control Effectiveness Assessment Data

### CEM-040 - Required Assessment Fields

| Field Name | Data Type | Purpose |
|---|---|---|
| control_assessment_id | STRING | Unique control assessment identifier |
| assessment_id | STRING | Associated risk assessment |
| control_id | STRING | Applicable control catalog reference |
| control_status | ENUM | Implementation or assessment status |
| design_factor | DECIMAL | Evaluated design effectiveness |
| implementation_factor | DECIMAL | Evaluated implementation effectiveness |
| operating_effectiveness_factor | DECIMAL | Evaluated operating effectiveness |
| raw_effectiveness | DECIMAL | Weighted effectiveness calculation |
| evidence_confidence_factor | DECIMAL | Evaluated evidence confidence |
| adjusted_effectiveness | DECIMAL | Evidence-adjusted effectiveness |
| applicability_rationale | TEXT | Supporting applicability decision |
| assessment_notes | TEXT | Documented control assessment conclusion |
| evaluated_by | STRING | Evaluating individual |
| evaluation_date | DATETIME | Control evaluation timestamp |

Associated evidence records, control-to-domain mappings, findings, gate outcomes, and applicable exception records shall be maintained through validated data relationships.

The Vendor Inventory Data Dictionary shall govern the final data definitions.

## 35. Roles and Responsibilities

| Role | Responsibility |
|---|---|
| TPRM Analyst | Coordinates evidence collection and performs assigned control assessments. |
| Information Security | Evaluates technical security controls and material deficiencies. |
| TPRM Program Lead | Oversees assessment methodology and quality assurance. |
| Business Owner | Provides service scope and business dependency information. |
| Enterprise Risk Management | Provides independent challenge of material risk conclusions. |
| Privacy Office | Evaluates applicable privacy controls. |
| Regulatory Compliance | Evaluates applicable compliance obligations. |
| Legal | Evaluates contractual and legal implications. |
| Business Continuity Management | Evaluates applicable resilience controls. |
| AI Governance | Evaluates applicable AI governance controls. |
| GRC Engineering | Implements controlled calculation and validation logic. |
| Internal Audit | Provides independent assurance over assessment governance. |

Decision authority shall remain subject to the RACI matrix and Delegation of Authority.

Internal Audit shall not assume operational control assessment approval responsibilities.

## 36. Independent Assessment Quality Assurance

### CEM-041 - Review Requirements

Quality reviews shall evaluate:

- Correct control applicability.
- Evidence relevance and reliability.
- Appropriate dimension scoring.
- Accurate calculation results.
- Appropriate confidence adjustment.
- Documented assessment uncertainty.
- Correct treatment of SOC report exceptions.
- Evaluation of applicable CUECs.
- Evaluation of fourth-party assurance limitations.
- Mandatory control gate outcomes.
- Findings identification.
- Compensating control treatment.
- Consistent application of configuration.

Applicable review coverage shall follow the TPRM Operating Standard and vendor-tier oversight configuration.

A reviewer shall not independently review their own assessment where independent review is required.

## 37. Proposed Python Implementation Logic

The control assessment engine shall:

1. Load the controlled risk scoring configuration.
2. Validate the control assessment record.
3. Validate control catalog references.
4. Evaluate control applicability.
5. Validate the implementation status.
6. Validate required assessment dimensions.
7. Reject invalid numeric factors.
8. Calculate raw control effectiveness.
9. Apply zero-credit rules where required.
10. Validate the evidence confidence factor.
11. Calculate adjusted control effectiveness.
12. Identify incomplete assessment conditions.
13. Map controls to applicable risk domains.
14. Validate relative control weights.
15. Calculate domain control effectiveness.
16. Preserve mandatory control failures.
17. Generate findings and review indicators.
18. Preserve assessment inputs and configuration versions.
19. Return structured calculation results.
20. Provide inputs to the residual risk engine.

The engine shall distinguish calculation validation from evidence validation.

A successful calculation does not establish that the underlying assessment evidence is accurate.

## 38. Configuration Traceability

The existing risk-scoring-config.yaml shall remain the authoritative proposed source for the following executable parameters.

| Configuration Path | Purpose |
|---|---|
| control_effectiveness.dimension_weights | Dimension weighting |
| control_effectiveness.rating_factors | Effectiveness rating factors |
| control_effectiveness.status_rules | Implementation and assessment status treatment |
| control_effectiveness.domain_aggregation | Risk-domain aggregation rules |
| control_effectiveness.safeguards | Unsupported effectiveness restrictions |
| evidence_confidence.factors | Evidence confidence factors |
| residual_risk.maximum_mitigation_factor | Maximum modeled risk reduction |
| mandatory_control_gates.gates | Mandatory governance requirements |
| findings.severity_rules | Remediation and escalation parameters |

The application shall not maintain conflicting hardcoded versions of these parameters.

The controlled baseline shall be reconciled before implementation.

## 39. Proposed Validation Test Scenarios

| Test ID | Scenario | Expected Result |
|---|---|---|
| CEM-TC-001 | All dimensions equal 1.00 | Raw effectiveness equals 1.00 |
| CEM-TC-002 | All dimensions equal 0.00 | Raw effectiveness equals 0.00 |
| CEM-TC-003 | Design 1.00, implementation 0.75, operation 0.50 | Raw effectiveness equals 0.7125 |
| CEM-TC-004 | Raw effectiveness 0.7125 and confidence 0.75 | Adjusted effectiveness equals 0.534375 |
| CEM-TC-005 | Evidence confidence equals zero | Adjusted effectiveness equals zero |
| CEM-TC-006 | Control is not implemented despite effective design | Overall effectiveness equals zero |
| CEM-TC-007 | Control status is unverified | Overall effectiveness equals zero |
| CEM-TC-008 | Material control remains unassessed | Finalization blocked |
| CEM-TC-009 | Approved non-applicable control | Excluded from applicable calculation |
| CEM-TC-010 | Non-applicable control lacks justification | Exclusion rejected |
| CEM-TC-011 | Control factor exceeds 1.00 | Input rejected |
| CEM-TC-012 | Control factor is negative | Input rejected |
| CEM-TC-013 | Control factor is Boolean | Input rejected |
| CEM-TC-014 | Control factor is NaN | Input rejected |
| CEM-TC-015 | Control factor is infinite | Input rejected |
| CEM-TC-016 | Dimension weights do not total 1.00 | Configuration validation fails |
| CEM-TC-017 | All applicable control weights equal zero | Calculation rejected |
| CEM-TC-018 | Missing required control mapping | Configuration issue reported |
| CEM-TC-019 | Illustrative weighted domain example | Domain effectiveness equals 0.605 |
| CEM-TC-020 | Inherent domain score 100 and effectiveness 0.605 | Residual domain score equals 51.60 |
| CEM-TC-021 | Mandatory MFA requirement fails | Activation gate remains blocked |
| CEM-TC-022 | Exception approved for failed control | Original effectiveness remains unchanged absent verified control changes |
| CEM-TC-023 | Future remediation commitment submitted | No current effectiveness credit |
| CEM-TC-024 | Duplicate mitigation credit identified | Duplicate credit prevented or flagged |
| CEM-TC-025 | Material CUEC remains unimplemented | Shared control exposure flagged for assessment |
| CEM-TC-026 | SOC report scope excludes assessed service | Assurance scope limitation identified |
| CEM-TC-027 | Bridge letter submitted for uncovered period | No automatic extension of independent assurance |
| CEM-TC-028 | Required independent reviewer is original assessor | Independent review prevented |
| CEM-TC-029 | Identical inputs and configuration version | Identical calculation output |
| CEM-TC-030 | Risk acceptance is recorded without control change | Effectiveness and residual calculation remain unchanged |

These scenarios represent proposed validation requirements.

Calculation tests shall be implemented during Phase 3.

Evidence review and workflow tests may require additional components developed during subsequent phases.

No successful test execution is claimed in this document.

## 40. Illustrative Vendor Assessment Scenarios

### Scenario 1 - Strong Design but No Implementation

| Attribute | Illustrative Value |
|---|---|
| Control Design | 1.00 |
| Implementation | 0.00 |
| Operating Effectiveness | 0.00 |
| Control Status | Not Implemented |
| Final Effectiveness | 0.00 |

Conclusion:

Documented design alone does not establish implemented protection.

### Scenario 2 - Effective Control With Limited Evidence

| Attribute | Illustrative Value |
|---|---|
| Control Design | 1.00 |
| Implementation | 1.00 |
| Operating Effectiveness | 1.00 |
| Raw Effectiveness | 1.00 |
| Evidence Confidence | 0.50 |
| Adjusted Effectiveness | 0.50 |

Conclusion:

Assessment uncertainty reduces the amount of supported mitigation credit.

### Scenario 3 - Strong Assurance With Mandatory Failure

A fictional vendor demonstrates strong control effectiveness across most applicable controls but fails an applicable mandatory privileged authentication requirement.

The mandatory gate remains unresolved despite favorable aggregate effectiveness.

Vendor activation remains subject to the governing mandatory control and exception requirements.

All scenarios are synthetic and do not represent actual vendor assessments.

## 41. Performance and Control Indicators

| Metric ID | Indicator | Proposed Target |
|---|---|---|
| CEM-KPI-001 | Applicable controls with documented assessment conclusions | 100% at finalization |
| CEM-KPI-002 | Material control deficiencies recorded | 100% |
| CEM-KPI-003 | Required independent reviews completed | 100% |
| CEM-KPI-004 | Control ratings supported by evidence references or documented evidence gaps | 100% |
| CEM-KRI-001 | Unsupported effectiveness credit | Zero |
| CEM-KRI-002 | Mandatory failures concealed by aggregate scores | Zero |
| CEM-KRI-003 | Unimplemented controls receiving unsupported effectiveness credit | Zero |
| CEM-KRI-004 | Approved exceptions recorded as implemented controls | Zero |
| CEM-KCI-001 | Required calculation validation tests passed | 100% before applicable release |

These are proposed performance targets rather than achieved results.

## 42. Requirements Traceability

| Model Component | Related Requirements |
|---|---|
| Security due diligence | POL-005, STD-009 to STD-014 |
| Control effectiveness | POL-006, STD-017, RAM-028 |
| Evidence confidence | RAM-029 |
| Domain control aggregation | RAM-030 |
| Baseline control catalog | STD-015 |
| Mandatory control requirements | STD-016, RAM-034 |
| Residual risk calculation | RAM-031, RAM-032 |
| Findings management | POL-009, STD-019 to STD-022 |
| Compensating controls | RAS-023, RAS-024 |
| Exception management | POL-011, EMP-027 |
| Assessment quality assurance | STD-037, RAM-038 |
| Controlled automation | POL-024, STD-040, STD-041 |
| Configuration management | RAM-040 |
| Data validation | DD-025 |

Traceability references shall be reconciled against the governing requirements catalog before implementation.

## 43. Model Limitations

The proposed control effectiveness methodology has the following limitations:

- Effectiveness factors reflect structured professional judgment.
- Assessment quality depends on evidence availability.
- Assurance reports may not cover every relevant control.
- Evidence confidence evaluation may contain subjectivity.
- Control effectiveness factors are not statistical probabilities.
- Control aggregation may simplify complex control dependencies.
- Duplicate or correlated mitigation effects require additional evaluation.
- Numerical results do not replace mandatory control requirements.
- Synthetic scenarios do not establish real-world predictive accuracy.
- The detailed control mapping catalog remains under development.

The methodology shall support professional decision-making rather than replace it.

## 44. Model Review and Maintenance

The TPRM Program Lead and Information Security shall coordinate model maintenance with applicable risk governance functions.

Review shall occur:

- At least annually.
- Following significant control assessment inconsistencies.
- Following material changes in the control catalog.
- Following changes in enterprise risk methodology.
- Following significant third-party incidents.
- Following material regulatory changes.
- Following material assurance or audit findings.
- Following significant application defects.

Material model changes shall require authorized methodology approval and regression testing.

Historical control assessments shall retain their applicable configuration and catalog versions.

## 45. Approval and Authorization

| Approval Authority | Status |
|---|---|
| Executive Risk Management Committee | Pending - Simulated |
| Chief Information Security Officer | Pending - Simulated |
| Chief Risk Officer | Pending - Simulated |
| Enterprise Risk Management | Pending - Simulated |
| Information Security | Pending - Simulated |
| TPRM Program Lead | Draft Prepared |
| GRC Engineering Validation | Pending Implementation |
| Independent Model Validation | Pending |

## 46. Document Revision History

| Version | Author | Description |
|---|---|---|
| 1.0 | Motunrayo Bamiro | Initial enterprise control effectiveness and evidence confidence methodology |

---

## Portfolio Disclaimer

This document is part of an independent professional cybersecurity portfolio developed for Nexora Financial Group, a fictional financial services organization.

All scoring factors, dimension weights, evidence confidence ratings, vendor scenarios, numerical calculations, and performance targets are proposed and simulated.

The methodology does not represent an approved corporate control assessment model, regulatory certification, production application, or independently validated enterprise control environment.

No confidential employer information, actual vendor SOC reports, proprietary security assessments, or production data are included.

---

**Developed by Motunrayo Bamiro, CISA**

Cybersecurity Governance | Third-Party Risk Management | Security Assurance | SOC 1 and SOC 2 | Control Assessment | GRC Engineering
