# Nexora Financial Group
## Enterprise Third-Party Residual Risk Methodology

---

## 1. Document Control

| Attribute | Details |
|---|---|
| Document ID | NFG-TPRM-RRM-001 |
| Document Title | Enterprise Third-Party Residual Risk Methodology |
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
- [Control Effectiveness Model](control-effectiveness-model.md)
- [Enterprise TPRM Policy](../02-policies-and-procedures/tprm-policy.md)
- [TPRM Operating Standard](../02-policies-and-procedures/tprm-operating-standard.md)
- [TPRM Operating Procedures](../02-policies-and-procedures/tprm-operating-procedures.md)
- [Delegation of Authority](../02-policies-and-procedures/delegation-of-authority.md)
- [Risk Acceptance Standard](../02-policies-and-procedures/risk-acceptance-standard.md)
- [Exception Management Procedure](../02-policies-and-procedures/exception-management-procedure.md)

## 2. Purpose

This methodology establishes a standardized, quantitative, and governance-controlled approach for determining residual risk associated with third-party service relationships.

Residual risk represents the exposure remaining after considering the effectiveness of applicable, implemented, and appropriately evidenced controls.

The methodology integrates inherent risk, control effectiveness, evidence confidence, mandatory control requirements, material domain risk floors, professional judgment, and authorized governance decisions.

It provides the mathematical and operational foundation for the proposed Python-based third-party risk scoring engine.

## 3. Objectives

- Establish consistent residual risk calculations.
- Quantify remaining third-party risk exposure.
- Integrate evidence-adjusted control effectiveness.
- Prevent unsupported risk reduction.
- Preserve material individual risk exposures.
- Establish governed residual risk classifications.
- Identify mandatory control failures.
- Support appropriate risk treatment recommendations.
- Establish risk-based escalation requirements.
- Support authorized risk acceptance decisions.
- Preserve independent vendor criticality classifications.
- Enable reproducible automated calculations.
- Maintain assessment traceability.
- Establish executable validation requirements.
- Support executive-level risk reporting.

## 4. Scope

This methodology applies to all in-scope third-party service relationships, including:

- Technology vendors.
- Cloud service providers.
- Financial service providers.
- Payment processors.
- Clearing and settlement service providers.
- Data processing providers.
- Software-as-a-Service providers.
- Managed service providers.
- Artificial intelligence service providers.
- Professional service providers.
- Critical operational service providers.
- Material fourth-party dependencies.

Residual risk shall be calculated primarily at the service relationship level.

Separate services provided by the same vendor may have different residual risk ratings.

## 5. Residual Risk Governance Principles

| ID | Requirement |
|---|---|
| RRM-001 | Residual risk shall be calculated using documented assessment inputs. |
| RRM-002 | Inherent risk shall remain independent of control effectiveness. |
| RRM-003 | Risk reduction shall reflect verified control effectiveness. |
| RRM-004 | Evidence confidence shall influence supported mitigation credit. |
| RRM-005 | Unimplemented controls shall not receive mitigation credit. |
| RRM-006 | Future remediation commitments shall not reduce current risk scores. |
| RRM-007 | Mandatory control failures shall remain independently evaluated. |
| RRM-008 | Aggregate risk scores shall not conceal severe domain exposures. |
| RRM-009 | Risk acceptance shall not independently reduce residual risk. |
| RRM-010 | Policy exceptions shall not constitute implemented controls. |
| RRM-011 | Residual risk shall not automatically reduce vendor criticality. |
| RRM-012 | Material assessment uncertainty shall remain visible. |
| RRM-013 | Risk treatment recommendations shall remain separate from approvals. |
| RRM-014 | Risk calculations shall be reproducible and version controlled. |
| RRM-015 | Authorized human decisions shall remain necessary. |

## 6. Key Definitions

| Term | Definition |
|---|---|
| Inherent Risk | Exposure existing before consideration of relevant controls. |
| Residual Risk | Exposure remaining after consideration of relevant verified controls. |
| Calculated Residual Rating | Risk classification derived directly from the numerical residual score. |
| Governed Residual Rating | Risk classification after applicable domain floors and authorized governance safeguards. |
| Control Effectiveness | Degree to which applicable controls achieve their intended objectives. |
| Evidence Confidence | Confidence supported by available assessment evidence. |
| Maximum Mitigation Factor | Proposed model parameter limiting risk reduction attributable to control effectiveness. |
| Risk Floor | Minimum governed rating established by an applicable risk condition. |
| Risk Appetite | Nature and amount of risk the organization is willing to accept. |
| Risk Tolerance | Defined boundaries around acceptable risk exposure. |
| Risk Treatment | Action selected to mitigate, avoid, transfer, or accept exposure. |
| Risk Acceptance | Authorized decision to retain identified residual risk. |
| Mandatory Control Gate | Requirement independently evaluated before an applicable governance transition. |

## 7. Residual Risk Assessment Architecture

```mermaid
flowchart TD
    A[Inherent Risk Domain Scores] --> D[Domain Residual Risk Calculation]
    B[Control Effectiveness Scores] --> C[Evidence Confidence Adjustment]
    C --> D
    E[Controlled YAML Configuration] --> D
    D --> F[Weighted Aggregate Residual Score]
    F --> G[Calculated Residual Rating]
    D --> H[Material Domain Risk Floor Evaluation]
    G --> I[Governed Residual Rating]
    H --> I
    J[Authorized Risk Overrides] --> I
    K[Mandatory Control Gates] --> L[Governance Eligibility Evaluation]
    I --> L
    L --> M[Risk Treatment Recommendation]
    M --> N[Independent Review]
    N --> O[Authorized Risk Decision]
    O --> P[Separate Vendor Activation Review]
```

This architecture represents the proposed target assessment process.

A successful calculation shall not independently establish authorization to activate a vendor.

## 8. Required Assessment Inputs

### RRM-016 - Calculation Input Requirements

| Input | Description |
|---|---|
| service_id | Unique service relationship identifier |
| assessment_id | Associated risk assessment identifier |
| domain_scores | Applicable normalized inherent risk domain scores |
| domain_weights | Controlled inherent risk domain weights |
| control_assessments | Applicable control evaluation records |
| control_statuses | Implementation and assessment statuses |
| evidence_confidence | Evaluated evidence confidence factors |
| control_domain_mappings | Approved control-to-domain relationships |
| control_weights | Relative weights within each risk domain |
| mandatory_gate_results | Applicable governance gate outcomes |
| risk_override_records | Applicable authorized overrides |
| assessment_uncertainty | Documented assessment limitations |
| configuration_version | Applied risk scoring configuration |
| methodology_version | Applied assessment methodology |

Inputs shall be validated before calculation.

Material missing information shall prevent final assessment issuance.

## 9. Inherent Risk Domain Configuration

The residual risk methodology shall use the same applicable risk domains and domain weights established in the Enterprise Risk Assessment Methodology.

| Domain ID | Risk Domain | Weight |
|---|---|---:|
| RD-001 | Cybersecurity | 20% |
| RD-002 | Data Privacy | 15% |
| RD-003 | Operational Risk | 10% |
| RD-004 | Regulatory and Compliance | 10% |
| RD-005 | Information Technology | 10% |
| RD-006 | Business Continuity | 10% |
| RD-007 | Financial Risk | 5% |
| RD-008 | Contractual Risk | 5% |
| RD-009 | Fourth-Party Risk | 5% |
| RD-010 | Concentration Risk | 4% |
| RD-011 | Artificial Intelligence | 3% |
| RD-012 | Reputational Risk | 3% |
| Total | | 100% |

The controlled risk-scoring-config.yaml file shall provide the authoritative proposed executable weights.

Residual risk calculations shall not independently modify inherent risk domain weights.

## 10. Control Effectiveness Inputs

### RRM-017 - Verified Mitigation Requirements

Control effectiveness shall follow the Enterprise Control Effectiveness Model.

The model uses three assessment dimensions:

| Dimension | Weight |
|---|---:|
| Control Design | 25% |
| Control Implementation | 35% |
| Operating Effectiveness | 40% |
| Total | 100% |

Raw Control Effectiveness =
(Design Factor x 0.25)
+ (Implementation Factor x 0.35)
+ (Operating Effectiveness Factor x 0.40)

Applicable controls that are not implemented or unverified shall receive zero supported effectiveness credit.

Material unassessed controls shall prevent final assessment completion.

Approved non-applicable controls shall be excluded only following documented justification and required review.

## 11. Evidence Confidence Adjustment

### RRM-018 - Evidence-Based Risk Reduction

| Confidence Level | Factor |
|---|---:|
| None | 0.00 |
| Low | 0.25 |
| Moderate | 0.50 |
| High | 0.75 |
| Strong | 1.00 |

Evidence-Adjusted Control Effectiveness =
Raw Control Effectiveness x Evidence Confidence Factor

Illustrative example:

Raw Control Effectiveness = 0.80

Evidence Confidence Factor = 0.75

Adjusted Control Effectiveness = 0.60

Evidence confidence shall reduce or preserve the raw effectiveness score.

Evidence confidence shall not increase control effectiveness above its raw calculated value.

## 12. Domain Control Effectiveness

### RRM-019 - Control Aggregation

Applicable controls shall be aggregated within each risk domain using controlled relative weights.

Domain Control Effectiveness =
Sum of (Adjusted Control Effectiveness x Control Weight)
/
Sum of Applicable Control Weights

The resulting domain effectiveness factor shall range from 0 to 1.

Control-to-domain mappings shall be documented and version controlled.

Duplicate mitigation credit shall be prevented or explicitly identified for review.

Missing applicable control mappings shall not result in an assumption of full effectiveness.

## 13. Maximum Mitigation Factor

### RRM-020 - Risk Reduction Limitation

The proposed maximum mitigation factor is:

Maximum Mitigation Factor = 0.80

This parameter limits the reduction attributable to modeled control effectiveness.

Even when applicable control effectiveness equals 1.00, the model retains 20% of the calculated inherent exposure.

The maximum mitigation factor represents a conservative internal modeling assumption.

It does not represent a statistically validated probability of loss or a universal industry requirement.

Changes to this factor shall require authorized methodology review and regression testing.

## 14. Domain-Level Residual Risk Formula

### RRM-021 - Quantitative Residual Risk

Residual Domain Score =
Inherent Domain Score
x (1 - (Domain Control Effectiveness x Maximum Mitigation Factor))

Where:

- Inherent Domain Score is normalized between 0 and 100.
- Domain Control Effectiveness ranges from 0 to 1.
- Maximum Mitigation Factor equals 0.80 in the proposed baseline.
- Residual Domain Score ranges from 0 to 100.

### Worked Example

Inherent Domain Score = 100

Domain Control Effectiveness = 0.75

Maximum Mitigation Factor = 0.80

Residual Domain Score =
100 x (1 - (0.75 x 0.80))

Residual Domain Score = 40.00

The modeled exposure has been reduced from 100 to 40.

The resulting domain rating is Medium.

## 15. Risk Reduction Sensitivity

The following table illustrates the effect of different control effectiveness factors on an inherent domain score of 100.

| Adjusted Control Effectiveness | Residual Domain Score |
|---:|---:|
| 0% | 100 |
| 25% | 80 |
| 50% | 60 |
| 75% | 40 |
| 100% | 20 |

The calculation illustrates the proposed maximum mitigation factor of 0.80.

Increasing verified control effectiveness reduces modeled residual exposure.

The model shall not imply that these percentages represent actual probabilities of adverse events.

## 16. Overall Residual Risk Calculation

### RRM-022 - Weighted Aggregate Score

Overall Residual Risk Score =
Sum of (Residual Domain Score x Applicable Domain Weight)
/
Sum of Applicable Domain Weights

The calculation shall use the same applicable domain population and weights used for the inherent risk calculation.

Approved non-applicable domains shall be excluded consistently from both calculations.

Unknown or unassessed domains shall not be excluded merely because assessment information is unavailable.

The final numerical score shall range from 0 to 100.

Under the proposed calculation model, the residual score shall not exceed its corresponding inherent score.

Additional material risks shall be reflected through corrected assessment inputs, governed risk floors, or authorized upward overrides rather than unsupported mathematical adjustments.

## 17. Complete Illustrative Residual Risk Calculation

### Case Study - Vertex Payment Systems

The following example uses the inherent risk domain scores established in the Enterprise Risk Assessment Methodology.

For demonstration, every applicable domain is assigned an evidence-adjusted control effectiveness factor of 0.75.

| Risk Domain | Weight | Inherent Score | Effectiveness | Residual Score | Weighted Residual Contribution |
|---|---:|---:|---:|---:|---:|
| Cybersecurity | 20% | 100 | 0.75 | 40 | 8.00 |
| Data Privacy | 15% | 75 | 0.75 | 30 | 4.50 |
| Operational | 10% | 75 | 0.75 | 30 | 3.00 |
| Regulatory Compliance | 10% | 50 | 0.75 | 20 | 2.00 |
| Information Technology | 10% | 75 | 0.75 | 30 | 3.00 |
| Business Continuity | 10% | 75 | 0.75 | 30 | 3.00 |
| Financial | 5% | 25 | 0.75 | 10 | 0.50 |
| Contractual | 5% | 50 | 0.75 | 20 | 1.00 |
| Fourth-Party | 5% | 50 | 0.75 | 20 | 1.00 |
| Concentration | 4% | 50 | 0.75 | 20 | 0.80 |
| Artificial Intelligence | 3% | 25 | 0.75 | 10 | 0.30 |
| Reputational | 3% | 25 | 0.75 | 10 | 0.30 |
| Total | 100% | | | | 27.40 |

### Assessment Summary

| Assessment Attribute | Illustrative Result |
|---|---|
| Vendor | Vertex Payment Systems |
| Service ID | SVC-000004 |
| Inherent Risk Score | 68.50 |
| Inherent Risk Rating | High |
| Business Criticality | Critical |
| Vendor Governance Tier | Critical |
| Calculated Residual Risk Score | 27.40 |
| Calculated Residual Rating | Low |
| Material Domain Risk Floor | None triggered |
| Governed Residual Rating | Low |
| Vendor Activation | Not determined |

This example assumes that supporting control assessments and evidence confidence inputs are valid.

The example is synthetic and does not represent a completed vendor assessment or approved activation decision.

## 18. Residual Risk Rating Thresholds

### RRM-023 - Numerical Risk Classification

| Rating | Score Range |
|---|---|
| Low | 0 to below 35 |
| Medium | 35 to below 60 |
| High | 60 to below 80 |
| Critical | 80 to 100 |

These thresholds shall remain consistent with the controlled risk scoring configuration.

Classification shall use the original unrounded numerical score.

Displayed results may be rounded to two decimal places.

### Boundary Conditions

| Numerical Score | Expected Rating |
|---:|---|
| 0.00 | Low |
| 34.99 | Low |
| 35.00 | Medium |
| 59.99 | Medium |
| 60.00 | High |
| 79.99 | High |
| 80.00 | Critical |
| 100.00 | Critical |

Scores outside the permitted range shall fail validation.

## 19. Material Domain Risk Floors

### RRM-024 - Aggregate Risk Safeguards

A favorable aggregate score may conceal severe exposure in a relatively low-weighted domain.

The following proposed risk floors shall apply:

| Condition | Minimum Governed Residual Rating |
|---|---|
| One applicable residual domain score of 80 or greater | High |
| Two or more applicable residual domain scores of 80 or greater | Critical |
| Applicable mandatory critical residual risk override | Critical |

The application shall evaluate risk floors independently of the aggregate numerical score.

The original numerical result shall remain unchanged.

A risk floor shall not be interpreted as a recalculation of the underlying numerical risk score.

## 20. Illustrative Material Domain Risk Floor

Assume the following fictional assessment:

| Risk Domain Group | Weight | Residual Score | Weighted Contribution |
|---|---:|---:|---:|
| Cybersecurity | 20% | 90 | 18.00 |
| All Other Applicable Domains | 80% | 10 | 8.00 |
| Total | 100% | | 26.00 |

Calculated Residual Risk Score = 26.00

Calculated Residual Rating = Low

However, the cybersecurity domain has a residual score of 90.

One severe residual domain triggers a minimum governed rating of High.

### Final Risk Output

| Attribute | Result |
|---|---|
| Calculated Residual Score | 26.00 |
| Calculated Residual Rating | Low |
| Severe Domain Count | 1 |
| Material Domain Risk Floor | High |
| Governed Residual Rating | High |

The calculated score remains 26.00.

The governed rating becomes High.

This safeguard prevents severe individual risks from being concealed by aggregate averaging.

## 21. Governed Residual Risk Rating

### RRM-025 - Final Governance Classification

The governed residual risk rating shall be the highest applicable rating arising from:

1. Calculated residual risk rating.
2. Material domain risk floor.
3. Applicable approved mandatory residual risk override.
4. Authorized upward residual risk override.

The rating order shall be:

Low = 1

Medium = 2

High = 3

Critical = 4

Where applicable risk floors or mandatory override rules remain unresolved, the assessment shall not be presented as finalized.

Mandatory activation gates shall remain separately evaluated.

A mandatory gate failure shall not automatically change the governed residual rating unless an approved risk-rating rule requires such a change.

## 22. Assessment Completeness and Uncertainty

### RRM-026 - Incomplete Assessment Treatment

Assessment records shall distinguish:

- Complete assessment inputs.
- Preliminary calculations.
- Missing mandatory responses.
- Unverified control assertions.
- Missing material control assessments.
- Unresolved applicability determinations.
- Missing control-to-domain mappings.
- Unresolved mandatory governance evaluations.

Preliminary calculations may be generated for decision support where appropriately labeled.

Material unresolved assessment conditions shall block finalization.

An incomplete assessment shall not be represented as a completed Low-risk assessment.

## 23. Missing and Non-Applicable Controls

| Assessment Condition | Required Treatment |
|---|---|
| Applicable and verified control | Include supported effectiveness. |
| Applicable but unimplemented control | Assign zero effectiveness credit. |
| Applicable but unverified control | Assign zero supported effectiveness credit. |
| Applicable but unassessed control | Assign conservative preliminary treatment and flag incompleteness. |
| Approved non-applicable control | Exclude from applicable weight denominator. |
| Unresolved control applicability | Require additional evaluation. |
| Missing control-domain mapping | Report configuration limitation. |

If no valid applicable control weights remain for an applicable risk domain, final calculation shall be blocked unless an explicitly approved no-control-required treatment applies.

The application shall not divide by zero or silently assign full effectiveness.

## 24. Mandatory Control Gate Evaluation

### RRM-027 - Independent Governance Requirements

The application shall evaluate the twelve mandatory control gates established in the TPRM Operating Standard.

| Gate ID | Requirement |
|---|---|
| MCG-001 | Accountable business ownership |
| MCG-002 | Required risk assessment |
| MCG-003 | Authorized sensitive information access |
| MCG-004 | Required privileged access MFA |
| MCG-005 | Restricted information protection |
| MCG-006 | Applicable incident notification obligations |
| MCG-007 | Material regulatory compliance |
| MCG-008 | Resolution or authorized treatment of critical findings |
| MCG-009 | Required critical-service resilience |
| MCG-010 | Authorized risk treatment decision |
| MCG-011 | Valid exception authorization |
| MCG-012 | Required contractual approval |

Mandatory control gates shall be evaluated independently of the residual risk calculation.

An applicable unresolved activation-blocking gate shall prevent standard vendor activation.

A permitted exception shall require explicit eligibility, valid authorization, appropriate scope, and satisfaction of applicable conditions.

Non-waivable requirements shall not be overridden.

## 25. Mandatory Gate Outcomes

| Gate Status | Governance Treatment |
|---|---|
| satisfied | Requirement demonstrated as satisfied. |
| failed | Applicable requirement remains unsatisfied. |
| pending | Required determination remains incomplete. |
| not_applicable | Excluded only following justified applicability review. |
| permitted_exception_authorized | Valid explicitly permitted exception applies. |

An approved exception shall not alter the underlying control implementation status.

Expired, revoked, suspended, or improperly scoped exceptions shall not satisfy mandatory gates.

Gate results shall remain traceable to their supporting assessment and authorization records.

## 26. Risk Acceptance and Residual Risk

### RRM-028 - Separation of Risk and Approval

Risk acceptance represents an authorized decision to retain existing exposure.

Risk acceptance does not constitute implementation of an additional control.

Therefore:

- Approved risk acceptance shall not reduce the numerical residual score.
- Approved risk acceptance shall not automatically reduce the governed residual rating.
- Approved risk acceptance shall not close associated findings as remediated.
- Approved risk acceptance shall not automatically change vendor criticality.
- Approved risk acceptance shall not independently authorize vendor activation.

Residual risk shall be recalculated when relevant assessment inputs or verified control effectiveness change.

## 27. Policy Exceptions and Residual Risk

### RRM-029 - Exception Treatment

A policy exception authorizes an eligible deviation from an applicable requirement.

The underlying control deficiency shall remain visible.

Exception approval alone shall not result in additional control effectiveness credit.

Verified compensating controls may affect residual risk only when their mitigation contribution is supported through appropriate assessment evidence.

Exception records, compensating controls, risk acceptance records, and residual risk calculations shall remain independently traceable.

## 28. Risk Treatment Recommendations

### RRM-030 - Risk-Based Management Response

| Governed Residual Rating | Proposed Management Response |
|---|---|
| Low | Standard risk treatment and applicable documented decision. |
| Medium | Documented mitigation or authorized risk acceptance. |
| High | Prioritized remediation, independent review, and executive-level acceptance where eligible. |
| Critical | Immediate escalation and enhanced treatment evaluation. |

Available treatment options include:

### Mitigate

Implement or improve controls to reduce identified exposure.

### Avoid

Discontinue or modify the activity producing unacceptable exposure.

### Transfer

Allocate specified financial or operational consequences through appropriate contractual or insurance arrangements.

Risk transfer shall not automatically eliminate regulatory accountability or operational exposure.

### Accept

Retain identified residual risk through an appropriately authorized governance decision.

The application shall recommend treatment pathways but shall not independently approve them.

## 29. Risk Acceptance Authority

### RRM-031 - Delegated Authorization

| Governed Residual Rating | Minimum Proposed Authority | Maximum Calendar Days |
|---|---|---:|
| Low | Delegated Business Risk Owner | 365 |
| Medium | Authorized Business Risk Approver | 180 |
| High | Designated Executive Risk Approver | 90 |
| Critical | Executive Risk Management Committee or higher authorized body | 30 |

The applicable authority shall follow the approved Delegation of Authority and Risk Acceptance Standard.

The stricter applicable exception, contractual, regulatory, or control-specific requirement shall govern.

Risk acceptance duration shall not establish approval eligibility.

Critical and High residual risks shall remain subject to applicable independent review and escalation requirements.

## 30. Vendor Criticality and Oversight

### RRM-032 - Independent Oversight Classification

Vendor governance tier shall remain independent of residual risk reduction.

| Vendor Tier | Monitoring Frequency | Reassessment Interval |
|---|---|---|
| Critical | Monthly | 12 months |
| High | Quarterly | 12 months |
| Medium | Semiannually | 24 months |
| Low | Annually | 36 months |

A Critical vendor with Low residual risk shall continue to receive Critical vendor oversight unless a separately authorized reclassification occurs.

Material changes in service dependency or inherent exposure may trigger reclassification.

Improved control effectiveness alone shall not automatically reduce the governance tier.

## 31. Remediation and Residual Risk Recalculation

### RRM-033 - Verified Control Changes

Residual risk recalculation shall occur following relevant verified changes, including:

- Implementation of previously missing controls.
- Improvement of deficient controls.
- Verified remediation of findings.
- Changes in evidence confidence.
- Material changes in vendor service scope.
- Significant third-party incidents.
- Changes in applicable fourth-party dependencies.
- Changes in information classification.
- Material regulatory or contractual changes.
- Updated risk assessment information.

A remediation plan or future completion commitment shall not independently reduce current residual risk.

Previous assessment results shall remain historically traceable.

The application shall distinguish reported remediation completion from independently validated closure.

## 32. Finding Severity and Residual Risk

Finding severity and overall residual risk shall remain distinct.

A relationship may have:

- Low calculated aggregate residual risk.
- High governed residual risk.
- One or more Critical findings.
- An unresolved mandatory activation gate.

Finding severity shall reflect the specific deficiency, exposure, and potential impact.

The overall residual score shall not independently determine the severity of every finding.

### Remediation Targets

| Finding Severity | Target Calendar Days |
|---|---:|
| Critical | 15 |
| High | 30 |
| Medium | 90 |
| Low | 180 |

Remediation deadlines shall follow the TPRM Operating Standard and controlled configuration.

## 33. Residual Risk Overrides

### RRM-034 - Controlled Professional Judgment

Authorized risk overrides may be used where numerical results do not adequately represent documented exposure.

Each override shall preserve:

- Original residual risk score.
- Original calculated rating.
- Applicable material domain risk floor.
- Proposed governed rating.
- Override rationale.
- Supporting evidence.
- Applicable approval authority.
- Required independent review.
- Effective date.
- Configuration version.

Upward overrides may reflect material exposure not adequately captured by the model.

Downward adjustments shall require validated corrections to underlying assessment inputs or an explicitly authorized methodology mechanism.

Downward adjustments shall not circumvent applicable mandatory risk floors or non-waivable obligations.

## 34. Residual Risk Assessment Record

### RRM-035 - Required Data Elements

| Field Name | Description |
|---|---|
| assessment_id | Associated assessment record |
| service_id | Assessed service relationship |
| inherent_risk_score | Weighted inherent risk score |
| inherent_risk_rating | Numerical inherent risk rating |
| domain_inherent_scores | Applicable normalized domain scores |
| domain_control_effectiveness | Evidence-adjusted domain control factors |
| domain_residual_scores | Calculated domain residual scores |
| residual_risk_score | Aggregate numerical residual risk |
| calculated_residual_rating | Rating derived from the numerical score |
| severe_domain_count | Number of applicable severe residual domains |
| material_domain_risk_floor | Applicable minimum governed rating |
| governed_residual_rating | Final governed risk rating |
| mandatory_gate_results | Applicable gate evaluations |
| activation_blocked | Derived activation-blocking indicator |
| assessment_uncertainty | Documented assessment limitations |
| recommended_treatment | Proposed risk treatment |
| assessment_status | Preliminary or finalized workflow condition |
| override_decision_id | Applicable authorized override reference |
| configuration_version | Applied scoring configuration |
| methodology_version | Applied assessment methodology |
| calculated_at | Calculation timestamp |
| assessed_by | Responsible assessor |
| reviewed_by | Applicable independent reviewer |

The physical database and detailed record schema shall follow the Vendor Inventory Data Dictionary and subsequent engineering design.

Calculated fields shall not be freely editable substitutes for approved assessment inputs.

## 35. Proposed Structured Calculation Output

The following JSON illustrates a simplified risk calculation result.

```json
{
  "assessment_id": "ASM-000004",
  "service_id": "SVC-000004",
  "vendor_name": "Vertex Payment Systems",
  "configuration_version": "1.0.0",
  "methodology_version": "1.0",
  "inherent_risk_score": 68.50,
  "inherent_risk_rating": "high",
  "criticality_rating": "critical",
  "vendor_tier": "critical",
  "residual_risk_score": 27.40,
  "calculated_residual_rating": "low",
  "severe_domain_count": 0,
  "material_domain_risk_floor": null,
  "governed_residual_rating": "low",
  "mandatory_gate_evaluation_complete": false,
  "recommended_treatment": "standard_treatment",
  "assessment_status": "preliminary",
  "activation_authorized": false,
  "synthetic_example": true
}
```

This example demonstrates the proposed output structure.

It is not a result generated by an implemented Python risk scoring engine.

## 36. Proposed Python Calculation Logic

The application shall perform the following sequence:

1. Load the controlled YAML configuration.
2. Validate methodology and configuration versions.
3. Validate the assessment and service identifiers.
4. Validate applicable inherent risk domain inputs.
5. Validate applicable domain weights.
6. Validate control assessment inputs.
7. Validate control implementation statuses.
8. Calculate raw control effectiveness.
9. Apply evidence confidence adjustments.
10. Apply zero-credit rules where required.
11. Validate control-to-domain mappings.
12. Calculate weighted domain control effectiveness.
13. Calculate residual risk for every applicable domain.
14. Calculate aggregate residual risk.
15. Determine the calculated residual rating.
16. Count severe residual risk domains.
17. Determine applicable material domain risk floors.
18. Evaluate applicable approved risk overrides.
19. Determine the governed residual rating.
20. Evaluate assessment completeness.
21. Evaluate mandatory control gate outcomes separately.
22. Determine the proposed risk treatment pathway.
23. Generate required review and escalation indicators.
24. Preserve original inputs and configuration references.
25. Return structured calculation results.

The calculation engine shall not independently authorize risk acceptance, policy exceptions, or vendor activation.

## 37. Configuration Traceability

The existing risk-scoring-config.yaml file shall serve as the authoritative proposed executable configuration.

| Configuration Path | Purpose |
|---|---|
| domain_weights | Inherent and residual domain weightings |
| risk_thresholds | Numerical classification thresholds |
| risk_rating_order | Relative risk classification ranking |
| control_effectiveness.dimension_weights | Control dimension scoring |
| control_effectiveness.rating_factors | Control assessment factors |
| control_effectiveness.status_rules | Missing or unimplemented control treatment |
| evidence_confidence.factors | Evidence confidence adjustments |
| residual_risk.maximum_mitigation_factor | Maximum modeled risk reduction |
| residual_risk.material_domain_risk_floors | Governed rating safeguards |
| residual_risk.governed_rating | Applicable classification rules |
| mandatory_control_gates.gates | Independent governance requirements |
| risk_acceptance.authority_matrix | Risk authorization limits |
| vendor_oversight | Monitoring and reassessment requirements |

Shared parameters shall not be maintained as conflicting independent configuration values.

Configuration references shall be validated during implementation.

## 38. Independent Quality Assurance

### RRM-036 - Residual Risk Review

Quality assurance activities shall evaluate:

- Assessment completeness.
- Inherent risk domain applicability.
- Control applicability.
- Control implementation status.
- Evidence confidence conclusions.
- Control-to-domain mappings.
- Relative control weights.
- Calculation accuracy.
- Risk threshold application.
- Material domain risk floors.
- Mandatory gate outcomes.
- Risk override authority.
- Risk treatment recommendations.
- Applicable assessment uncertainty.
- Configuration version.
- Supporting review evidence.

### Review Coverage

| Vendor Tier | Minimum Secondary Review Coverage |
|---|---:|
| Critical | 100% |
| High | 100% |
| Medium | 20% |
| Low | 10% |

Material risk acceptance requests and applicable mandatory control failures shall receive required review regardless of ordinary sampling coverage.

Reviewers shall not independently review their own work where independent review is required.

## 39. Proposed Validation Test Scenarios

| Test ID | Scenario | Expected Result |
|---|---|---|
| RRM-TC-001 | Inherent score 100 and effectiveness 0 | Residual score equals 100 |
| RRM-TC-002 | Inherent score 100 and effectiveness 0.25 | Residual score equals 80 |
| RRM-TC-003 | Inherent score 100 and effectiveness 0.50 | Residual score equals 60 |
| RRM-TC-004 | Inherent score 100 and effectiveness 0.75 | Residual score equals 40 |
| RRM-TC-005 | Inherent score 100 and effectiveness 1.00 | Residual score equals 20 |
| RRM-TC-006 | Inherent score equals zero | Numerical residual score equals zero |
| RRM-TC-007 | Inherent score exceeds 100 | Input rejected |
| RRM-TC-008 | Inherent score is negative | Input rejected |
| RRM-TC-009 | Effectiveness exceeds 1 | Input rejected |
| RRM-TC-010 | Effectiveness is negative | Input rejected |
| RRM-TC-011 | Mitigation factor exceeds 1 | Configuration validation fails |
| RRM-TC-012 | Numeric input is NaN or infinite | Input rejected |
| RRM-TC-013 | Numeric input is Boolean | Input rejected |
| RRM-TC-014 | All applicable domain weights total zero | Calculation rejected |
| RRM-TC-015 | Approved non-applicable domain excluded | Remaining weights normalized |
| RRM-TC-016 | Residual score equals 34.99 | Low |
| RRM-TC-017 | Residual score equals 35 | Medium |
| RRM-TC-018 | Residual score equals 60 | High |
| RRM-TC-019 | Residual score equals 80 | Critical |
| RRM-TC-020 | One residual domain score equals 80 | Governed rating at least High |
| RRM-TC-021 | Two residual domain scores equal 80 | Governed rating Critical |
| RRM-TC-022 | Low aggregate score with severe domain exposure | Applicable risk floor applied |
| RRM-TC-023 | Material control remains unassessed | Finalization blocked |
| RRM-TC-024 | Control status is not implemented | Zero supported mitigation credit |
| RRM-TC-025 | Evidence confidence equals zero | Zero adjusted effectiveness |
| RRM-TC-026 | Mandatory gate remains failed | Standard activation blocked |
| RRM-TC-027 | Non-waivable obligation remains unsatisfied | Ordinary acceptance or exception prohibited |
| RRM-TC-028 | Risk acceptance approved without control change | Numerical score unchanged |
| RRM-TC-029 | Exception approved without control change | Numerical score unchanged |
| RRM-TC-030 | Future remediation commitment recorded | Current score unchanged |
| RRM-TC-031 | Verified effectiveness increases with other inputs unchanged | Residual score does not increase |
| RRM-TC-032 | Critical vendor achieves Low residual risk | Governance tier remains Critical |
| RRM-TC-033 | Vertex illustrative assessment inputs used | Aggregate residual score equals 27.40 |
| RRM-TC-034 | Aggregate residual score 26 with one severe domain | Governed rating High |
| RRM-TC-035 | Identical inputs and configuration | Identical calculation output |
| RRM-TC-036 | Missing control-to-domain mapping | Configuration limitation reported |
| RRM-TC-037 | Unauthorized downward override requested | Override rejected |
| RRM-TC-038 | Pending renewal of expired exception | Expired exception remains invalid |
| RRM-TC-039 | Display rounding changes apparent boundary | Classification uses unrounded result |
| RRM-TC-040 | Historical assessment uses prior configuration | Original configuration reference preserved |

These scenarios represent proposed validation requirements.

Mathematical unit tests shall be implemented during Phase 3.

Authorization, evidence verification, lifecycle, and workflow tests shall be implemented as their respective application components become available.

No successful automated test execution is claimed in this document.

## 40. Illustrative End-to-End Vendor Scenarios

### Scenario A - Critical Service With Effective Controls

| Attribute | Illustrative Result |
|---|---|
| Vendor | Vertex Payment Systems |
| Inherent Risk | High |
| Business Criticality | Critical |
| Calculated Residual Risk | Low |
| Vendor Governance Tier | Critical |

Management response:

Maintain enhanced oversight despite favorable residual risk.

Complete applicable contractual, risk treatment, and activation requirements.

### Scenario B - Low Aggregate Risk With Severe Domain Exposure

| Attribute | Illustrative Result |
|---|---|
| Aggregate Residual Score | 26.00 |
| Calculated Rating | Low |
| Severe Residual Domains | One |
| Governed Residual Rating | High |

Management response:

Apply the High residual risk treatment pathway and applicable executive approval requirements.

### Scenario C - Favorable Residual Risk With Mandatory Failure

| Attribute | Illustrative Result |
|---|---|
| Vendor | Apex Cloud Solutions |
| Calculated Residual Risk | Medium |
| Mandatory Gate | MCG-004 |
| Gate Outcome | Failed |
| Activation Status | Blocked |

Management response:

Evaluate remediation, permissible compensating controls, and explicit exception eligibility.

A favorable numerical result shall not independently authorize activation.

### Scenario D - Risk Accepted Without Remediation

| Attribute | Illustrative Result |
|---|---|
| Residual Risk Score | 72.00 |
| Governed Residual Rating | High |
| Risk Acceptance Status | Approved - Illustrative |
| Verified Control Change | None |
| Updated Residual Risk Score | 72.00 |

Management response:

Monitor the accepted exposure and associated authorization period.

Do not report the risk as remediated.

All scenarios are fictional.

## 41. Executive Reporting Requirements

### RRM-037 - Residual Risk Visibility

Executive reporting shall distinguish:

- Inherent risk distribution.
- Calculated residual risk distribution.
- Governed residual risk distribution.
- Vendor criticality distribution.
- Vendor governance tiers.
- Severe residual risk domains.
- Material domain risk floors.
- Mandatory control failures.
- High and Critical residual exposures.
- Outstanding findings.
- Risk acceptance records.
- Policy exceptions.
- Expired authorizations.
- Risk reduction following verified remediation.
- Incomplete assessments.
- Material assessment uncertainty.
- Risk overrides.
- Configuration versions.

Preliminary results shall remain distinguishable from finalized assessments.

Executive reporting shall not present synthetic expected vendor tiers as calculated assessment outcomes.

## 42. Performance and Risk Indicators

| Metric ID | Indicator | Proposed Target |
|---|---|---|
| RRM-KPI-001 | Finalized assessments with valid calculation inputs | 100% |
| RRM-KPI-002 | Residual risk results retaining configuration references | 100% |
| RRM-KPI-003 | Applicable material domain risk floors evaluated | 100% |
| RRM-KPI-004 | Required independent reviews completed | 100% |
| RRM-KPI-005 | High and Critical risks routed appropriately | 100% |
| RRM-KRI-001 | Unsupported residual risk reductions | Zero |
| RRM-KRI-002 | Mandatory failures concealed by aggregate scores | Zero |
| RRM-KRI-003 | Unauthorized residual risk overrides | Zero |
| RRM-KRI-004 | Risk acceptances incorrectly recorded as remediation | Zero |
| RRM-KRI-005 | Incomplete assessments represented as finalized | Zero |
| RRM-KCI-001 | Required calculation validation tests passed | 100% before applicable release |

These metrics represent proposed targets rather than achieved business results.

## 43. Model Calibration and Sensitivity Analysis

### RRM-038 - Validation Requirements

Model calibration shall evaluate:

- Reasonableness of domain weights.
- Effectiveness dimension weightings.
- Evidence confidence adjustments.
- Maximum mitigation factor.
- Risk rating thresholds.
- Material domain risk floors.
- Extreme input conditions.
- Missing and non-applicable controls.
- Correlated control effectiveness.
- Duplicate mitigation credit.
- Differences between calculated outcomes and professional judgment.
- Stability across equivalent assessment scenarios.
- Effects of verified remediation.

The synthetic pilot shall support validation across 25 service relationships.

Expected scenario classifications shall not be used to force calculated outputs.

Differences between expected and calculated outcomes shall be documented and investigated.

## 44. Requirements Traceability

| Methodology Component | Related Requirements |
|---|---|
| Inherent risk inputs | RAM-016 to RAM-023 |
| Control effectiveness | RAM-028, CEM-019 |
| Evidence confidence | RAM-029, CEM-026, CEM-032 |
| Control aggregation | RAM-030, CEM-034 |
| Domain residual risk | RAM-031 |
| Aggregate residual risk | RAM-032 |
| Material domain risk floors | RAM-033 |
| Mandatory control gates | STD-016, RAM-034 |
| Authorized overrides | RAM-035 |
| Risk treatment | POL-008, RAM-036 |
| Risk acceptance | POL-010, RAM-037 |
| Exception governance | POL-011, EMP-029 |
| Vendor classification | RAM-026, VCM-018 |
| Assessment quality assurance | STD-037, RAM-038 |
| Configuration management | RAM-040 |
| Assessment records | RAM-041, DD-020 |
| Controlled automation | POL-024, STD-040, STD-041 |
| Authorized human decisions | SR-012 |

Traceability references shall be reconciled against the governing requirements catalog before implementation.

## 45. Model Limitations

The proposed residual risk model has the following limitations:

- Domain weights represent organizational judgment.
- Control effectiveness factors are structured assessment indicators.
- Evidence confidence may involve professional judgment.
- The maximum mitigation factor is not statistically calibrated.
- Risk domain exposures may be correlated.
- Linear mitigation may simplify complex control dependencies.
- Aggregate numerical scores may not capture all material risk conditions.
- A minimum numerical inherent score can produce a zero residual score.
- Risk scores do not represent actual financial loss estimates.
- Risk scores do not represent probabilities of adverse events.
- Synthetic assessment data cannot establish real-world predictive validity.
- Full implementation depends on controlled assessment and control mapping datasets.

Mandatory governance rules and documented professional judgment shall supplement the quantitative methodology.

## 46. Methodology Review and Maintenance

The TPRM Program Lead and Enterprise Risk Management shall coordinate methodology maintenance.

Review shall occur:

- At least annually.
- Following material changes in enterprise risk appetite.
- Following significant third-party incidents.
- Following material regulatory developments.
- Following major control assessment inconsistencies.
- Following significant model validation failures.
- Following material configuration changes.
- Following significant internal or external audit findings.

Material methodology changes shall require appropriate authorization, version management, and regression testing.

Historical calculations shall preserve the configuration applicable at the time of assessment.

## 47. Implementation Dependencies

The following components shall support full residual risk implementation:

| Component | Required Capability |
|---|---|
| Vendor Inventory | Validated service relationship records |
| Inherent Risk Questionnaire | Controlled question and scoring definitions |
| Assessment Response Dataset | Completed synthetic inherent risk responses |
| Criticality Response Dataset | Completed synthetic business dependency responses |
| Control Catalog | Applicable baseline control definitions |
| Control-Domain Mapping | Controlled risk domain relationships and weights |
| Control Assessment Dataset | Synthetic control evaluation inputs |
| Risk Scoring Configuration | Centralized calculation parameters |
| Python Risk Scoring Engine | Reproducible calculation logic |
| Automated Tests | Mathematical and input validation |
| Authorization Module | Independent governance decision validation |
| Database | Persistent and traceable assessment records |

The initial Python engine may use controlled test fixtures to validate individual calculations.

Full pilot assessment results shall require completed and validated synthetic assessment inputs.

## 48. Approval and Authorization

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

## 49. Document Revision History

| Version | Author | Description |
|---|---|---|
| 1.0 | Motunrayo Bamiro | Initial quantitative residual risk methodology, governance safeguards, and proposed calculation requirements |

---

## Portfolio Disclaimer

This document is part of an independent professional cybersecurity portfolio developed for Nexora Financial Group, a fictional financial services organization.

All vendor scenarios, numerical calculations, control effectiveness factors, risk floors, risk ratings, approval authorities, and performance targets are proposed or simulated.

The methodology does not represent an approved corporate risk model, statistically validated loss prediction methodology, regulatory certification, or completed production application.

No confidential employer information, actual vendor assessments, proprietary risk models, or production data are included.

---

**Developed by Motunrayo Bamiro, CISA**

Cybersecurity Governance | Enterprise Risk Management | Third-Party Risk Management | Quantitative Risk Assessment | GRC Engineering | Compliance Automation
