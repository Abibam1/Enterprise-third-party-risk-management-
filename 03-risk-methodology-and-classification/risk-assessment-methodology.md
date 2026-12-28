# Nexora Financial Group
## Enterprise Third-Party Risk Assessment Methodology

---

## 1. Document Control

| Attribute | Details |
|---|---|
| Document ID | NFG-TPRM-RAM-001 |
| Document Title | Enterprise Third-Party Risk Assessment Methodology |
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

- [Project Charter](../01-program-governance/project-charter.md)
- [Business Requirements Document](../01-program-governance/business-requirements.md)
- [Governance Operating Model](../01-program-governance/governance-operating-model.md)
- [Enterprise TPRM Policy](../02-policies-and-procedures/tprm-policy.md)
- [TPRM Operating Standard](../02-policies-and-procedures/tprm-operating-standard.md)
- [TPRM Standard Operating Procedures](../02-policies-and-procedures/tprm-operating-procedures.md)
- [RACI Matrix](../02-policies-and-procedures/raci-matrix.md)
- [Delegation of Authority](../02-policies-and-procedures/delegation-of-authority.md)
- [Risk Acceptance Standard](../02-policies-and-procedures/risk-acceptance-standard.md)
- [Exception Management Procedure](../02-policies-and-procedures/exception-management-procedure.md)

## 2. Purpose

This methodology establishes a standardized, repeatable, risk-based approach for evaluating third-party relationships across Nexora Financial Group.

The methodology integrates qualitative assessment, quantitative scoring, business criticality, control effectiveness, evidence quality, mandatory control requirements, residual risk evaluation, and authorized risk treatment decisions.

The methodology shall support consistent risk assessment outcomes while preserving professional judgment, independent review, and accountable business decision-making.

It also establishes the mathematical and governance foundation for the proposed enterprise TPRM risk scoring engine.

## 3. Objectives

- Establish consistent third-party risk assessment criteria.
- Quantify inherent risk exposure.
- Evaluate business criticality independently of security maturity.
- Establish risk-based vendor classification.
- Determine applicable due diligence requirements.
- Evaluate security control effectiveness.
- Assess supporting evidence quality.
- Calculate residual risk exposure.
- Prevent favorable aggregate scores from concealing material control deficiencies.
- Establish risk treatment recommendations.
- Support controlled risk assessment automation.
- Maintain traceable assessment conclusions.
- Enable reproducible risk calculations.
- Establish measurable validation and testing requirements.

## 4. Scope

This methodology applies to in-scope third-party service relationships, including:

- Technology vendors.
- Cloud service providers.
- Software-as-a-Service providers.
- Financial service providers.
- Payment processing providers.
- Data processing providers.
- Professional service providers.
- Managed service providers.
- Artificial intelligence service providers.
- Infrastructure providers.
- Critical operational service providers.
- Material fourth-party dependencies.

Risk shall be evaluated primarily at the service relationship level.

A single vendor may provide multiple services with different risk exposures, business owners, information classifications, and criticality designations.

## 5. Assessment Principles

| ID | Principle |
|---|---|
| RAM-001 | Risk assessments shall follow standardized assessment criteria. |
| RAM-002 | Inherent risk shall be evaluated before considering control effectiveness. |
| RAM-003 | Business criticality shall remain distinct from residual risk. |
| RAM-004 | Control effectiveness shall be supported by appropriate evidence. |
| RAM-005 | Unsupported control assertions shall not receive unverified risk reduction credit. |
| RAM-006 | Mandatory control failures shall be evaluated independently of weighted scores. |
| RAM-007 | Non-waivable obligations shall not be overridden through scoring. |
| RAM-008 | Assessment uncertainty shall remain visible. |
| RAM-009 | Risk treatment decisions shall remain separate from risk calculations. |
| RAM-010 | Authorized human review shall remain necessary for material decisions. |
| RAM-011 | Risk scoring configurations shall be version controlled. |
| RAM-012 | Material methodology changes shall receive authorized approval. |
| RAM-013 | Assessment results shall be reproducible from documented inputs. |
| RAM-014 | Risk acceptance shall not independently reduce calculated residual risk. |
| RAM-015 | Missing assessment information shall not be interpreted as minimal risk. |

## 6. Risk Assessment Terminology

| Term | Definition |
|---|---|
| Inherent Risk | Exposure associated with a service before considering relevant controls. |
| Business Criticality | Importance of a service to organizational operations and business objectives. |
| Vendor Risk Tier | Governance classification determining applicable oversight requirements. |
| Control Effectiveness | Degree to which applicable controls are designed, implemented, and operating effectively. |
| Evidence Quality | Reliability and sufficiency of supporting assessment information. |
| Residual Risk | Exposure remaining after considering relevant verified controls. |
| Risk Appetite | Nature and amount of risk the organization is willing to accept. |
| Risk Tolerance | Defined boundaries around acceptable risk exposure. |
| Mandatory Control Gate | Requirement that must be resolved or permissibly addressed before an applicable lifecycle transition. |
| Risk Override | Authorized adjustment supported by documented governance criteria. |
| Risk Score | Numerical indicator generated through the approved assessment methodology. |

## 7. Risk Assessment Architecture

```mermaid
flowchart TD
    A[Vendor Intake] --> B[Validate Assessment Inputs]
    B --> C[Inherent Risk Assessment]
    B --> D[Business Criticality Assessment]
    C --> E[Vendor Risk Classification]
    D --> E
    E --> F[Determine Due Diligence Requirements]
    F --> G[Evaluate Applicable Controls]
    G --> H[Evaluate Evidence Quality]
    H --> I[Calculate Residual Risk]
    I --> J[Evaluate Mandatory Control Gates]
    J --> K[Independent Review]
    K --> L[Risk Treatment Recommendation]
    L --> M[Authorized Risk Decision]
    M --> N[Separate Vendor Activation Review]
```

The assessment architecture represents the proposed target process.

The numerical risk assessment engine shall not independently authorize vendor activation.

## 8. Risk Assessment Stages

| Stage | Primary Output |
|---|---|
| Intake Validation | Complete vendor and service relationship record |
| Inherent Risk Assessment | Inherent risk score and rating |
| Business Criticality Assessment | Criticality score and designation |
| Vendor Classification | Assigned governance tier |
| Due Diligence | Applicable security assessment evidence |
| Control Evaluation | Control effectiveness conclusions |
| Evidence Evaluation | Evidence confidence and uncertainty |
| Residual Risk Assessment | Numerical and governed residual risk rating |
| Mandatory Control Evaluation | Applicable gate outcomes |
| Risk Treatment | Recommended management action |
| Independent Review | Validated assessment conclusion |
| Authorized Decision | Documented risk treatment authorization |

## 9. Inherent Risk Domains and Weightings

### RAM-016 - Domain Weighting Model

The proposed inherent risk methodology evaluates twelve risk domains.

| Domain ID | Risk Domain | Weight |
|---|---|---:|
| RD-001 | Cybersecurity Risk | 20% |
| RD-002 | Data Privacy Risk | 15% |
| RD-003 | Operational Risk | 10% |
| RD-004 | Regulatory and Compliance Risk | 10% |
| RD-005 | Information Technology Risk | 10% |
| RD-006 | Business Continuity and Resilience Risk | 10% |
| RD-007 | Financial Risk | 5% |
| RD-008 | Contractual Risk | 5% |
| RD-009 | Fourth-Party Risk | 5% |
| RD-010 | Concentration Risk | 4% |
| RD-011 | Artificial Intelligence Risk | 3% |
| RD-012 | Reputational Risk | 3% |
| Total | Enterprise Inherent Risk | 100% |

### Weighting Rationale

Cybersecurity and data privacy receive the highest proposed weights because the fictional enterprise relies on interconnected financial technology services and the protection of sensitive information.

Operational risk, regulatory compliance, information technology, and operational resilience receive significant weight because disruption or control failure may affect business continuity and financial services obligations.

The remaining domains capture additional financial, contractual, supply chain, concentration, artificial intelligence, and reputational exposures.

These weightings represent proposed internal governance decisions.

They are not prescribed by NIST, ISO, SOC reporting standards, or any particular regulation.

The model shall be evaluated through scenario testing and sensitivity analysis before simulated approval.

## 10. Inherent Risk Scoring Scale

### RAM-017 - Risk Response Scale

Each applicable inherent risk question shall receive a score from 1 to 5.

| Score | Risk Level | General Interpretation |
|---:|---|---|
| 1 | Minimal | Limited exposure |
| 2 | Low | Relatively low exposure |
| 3 | Moderate | Meaningful exposure |
| 4 | High | Significant exposure |
| 5 | Severe | Extensive or potentially critical exposure |

Questions shall evaluate the nature of the service rather than the vendor's existing control maturity.

Example:

A vendor processing restricted financial information may receive a high inherent data privacy score even when it maintains effective encryption controls.

Encryption effectiveness shall be evaluated during control assessment rather than used to reduce inherent risk.

## 11. Inherent Risk Questionnaire Design

### RAM-018 - Question Structure

Each inherent risk question shall contain:

- Unique question identifier.
- Associated risk domain.
- Question text.
- Permitted response options.
- Response-to-score mapping.
- Question weight.
- Applicability criteria.
- Mandatory response indicator.
- Supporting rationale requirements.
- Potential escalation indicator.
- Configuration version.

Question weights shall be normalized within their respective domains.

Questions shall not receive additional weight solely because similar questions appear in multiple assessment sections.

The questionnaire shall distinguish service exposure from control effectiveness.

## 12. Domain Risk Score Calculation

### RAM-019 - Weighted Domain Score

Where multiple questions apply to a risk domain, the domain score shall be calculated using a weighted average.

Domain Score = Sum of (Question Score x Question Weight)
               / Sum of Applicable Question Weights

The resulting domain score shall remain between 1 and 5.

### Illustrative Cybersecurity Domain

| Question | Score | Relative Weight | Weighted Value |
|---|---:|---:|---:|
| External system connectivity | 5 | 40% | 2.00 |
| Privileged access exposure | 4 | 35% | 1.40 |
| Sensitive system dependency | 3 | 25% | 0.75 |
| Total | | 100% | 4.15 |

Calculated cybersecurity domain score: 4.15 out of 5.

Where an applicable mandatory question is unanswered, the domain assessment shall remain incomplete.

Missing responses shall not be automatically scored as 1.

## 13. Risk Score Normalization

### RAM-020 - Normalization Formula

Domain scores shall be converted from a 1-to-5 scale to a 0-to-100 scale.

Normalized Domain Score = ((Domain Score - 1) / 4) x 100

| Domain Score | Normalized Score |
|---:|---:|
| 1 | 0 |
| 2 | 25 |
| 3 | 50 |
| 4 | 75 |
| 5 | 100 |

For a cybersecurity domain score of 4.15:

Normalized Domain Score = ((4.15 - 1) / 4) x 100

Normalized Domain Score = 78.75

A normalized score of zero represents the minimum exposure within this model.

It does not establish that the relationship is completely risk free.

## 14. Overall Inherent Risk Calculation

### RAM-021 - Weighted Inherent Risk Formula

The overall inherent risk score shall be calculated as:

Inherent Risk Score =
Sum of (Normalized Domain Score x Applicable Domain Weight)
/
Sum of Applicable Domain Weights

Where all twelve domains apply and weights total 100%, this is equivalent to summing each normalized domain score multiplied by its percentage weight.

The calculated score shall range from 0 to 100.

### Illustrative Calculation

| Risk Domain | Weight | Domain Score | Weighted Contribution |
|---|---:|---:|---:|
| Cybersecurity | 20% | 5 | 20.00 |
| Data Privacy | 15% | 4 | 11.25 |
| Operational | 10% | 4 | 7.50 |
| Regulatory and Compliance | 10% | 3 | 5.00 |
| Information Technology | 10% | 4 | 7.50 |
| Business Continuity | 10% | 4 | 7.50 |
| Financial | 5% | 2 | 1.25 |
| Contractual | 5% | 3 | 2.50 |
| Fourth-Party | 5% | 3 | 2.50 |
| Concentration | 4% | 3 | 2.00 |
| Artificial Intelligence | 3% | 2 | 0.75 |
| Reputational | 3% | 2 | 0.75 |
| Total | 100% | | 68.50 |

Calculated Inherent Risk Score: 68.50

Calculated Inherent Risk Rating: High

The calculation represents an illustrative scenario rather than an actual vendor assessment.

## 15. Risk Rating Thresholds

### RAM-022 - Numerical Risk Classification

| Rating | Score Range |
|---|---|
| Low | 0 to below 35 |
| Medium | 35 to below 60 |
| High | 60 to below 80 |
| Critical | 80 to 100 |

Threshold comparisons shall use the unrounded calculation result.

Displayed values may be rounded to two decimal places.

The system shall preserve sufficient precision to reproduce assessment conclusions.

### Boundary Conditions

| Score | Expected Rating |
|---:|---|
| 0.00 | Low |
| 34.99 | Low |
| 35.00 | Medium |
| 59.99 | Medium |
| 60.00 | High |
| 79.99 | High |
| 80.00 | Critical |
| 100.00 | Critical |

Scores below zero or above 100 shall fail validation.

The proposed thresholds shall be evaluated during model calibration.

## 16. Applicability and Missing Information

### RAM-023 - Applicability Rules

Assessment responses shall distinguish:

| Response Status | Treatment |
|---|---|
| Answered | Include in applicable calculation |
| Not Applicable | Exclude only when justified and reviewed |
| Unknown | Flag uncertainty and require follow-up |
| Not Assessed | Mark assessment incomplete |
| Pending Evidence | Maintain outstanding assessment status |

A domain shall be excluded only when non-applicability is documented and authorized according to assessment procedures.

Applicable weights shall be normalized after approved exclusions.

A domain shall not be excluded merely because information is unavailable.

If no valid applicable domain weights remain, the application shall reject the calculation.

Material unanswered questions shall prevent issuance of a final numerical risk conclusion.

## 17. Business Criticality Assessment

### RAM-024 - Criticality Evaluation

Business criticality shall evaluate the organization's dependency on a third-party service independently of security control effectiveness.

| Criticality Factor | Proposed Weight |
|---|---:|
| Business interruption impact | 30% |
| Critical business service dependency | 25% |
| Customer and financial impact | 15% |
| Vendor substitutability | 15% |
| Recovery time sensitivity | 10% |
| Dependency concentration | 5% |
| Total | 100% |

Each factor shall receive a score from 1 to 5.

Higher scores represent greater operational dependency or business impact.

The same normalization approach used for inherent risk shall be applied to criticality factors.

Business Criticality Score =
Sum of (Normalized Factor Score x Factor Weight)
/
Sum of Applicable Factor Weights

### Criticality Rating

| Rating | Score Range |
|---|---|
| Low | 0 to below 35 |
| Medium | 35 to below 60 |
| High | 60 to below 80 |
| Critical | 80 to 100 |

The detailed business criticality model shall establish factor-specific scoring criteria.

## 18. Mandatory Criticality Overrides

### RAM-025 - Critical Service Designation

A service shall receive a Critical designation when an approved mandatory criticality criterion applies, regardless of its numerical weighted score.

Proposed criteria include:

- Direct dependency of an identified critical business service where disruption would exceed approved impact tolerance.
- Material dependency on a service without a viable substitute within the required recovery period.
- Explicit critical designation required by an applicable regulatory or enterprise governance determination.

Mandatory designation shall be supported by documented business impact information and appropriate review.

The calculated criticality score shall remain visible alongside the governed criticality designation.

## 19. Vendor Risk Classification

### RAM-026 - Governance Tier Calculation

The preliminary vendor governance tier shall be the higher of:

- Inherent risk rating.
- Business criticality rating.

Mandatory criticality overrides shall establish a Critical tier when applicable.

### Illustrative Tier Matrix

| Inherent Risk | Business Criticality | Preliminary Vendor Tier |
|---|---|---|
| Low | Low | Low |
| Low | Medium | Medium |
| Low | High | High |
| Low | Critical | Critical |
| Medium | Low | Medium |
| Medium | Medium | Medium |
| Medium | High | High |
| Medium | Critical | Critical |
| High | Low | High |
| High | Medium | High |
| High | High | High |
| High | Critical | Critical |
| Critical | Any Rating | Critical |

The final governance tier shall include applicable authorized overrides.

Residual risk reduction shall not automatically reduce vendor criticality or the assigned oversight tier.

## 20. Risk-Based Assessment Requirements

### RAM-027 - Tier-Based Oversight

| Vendor Tier | Assessment Depth | Monitoring | Reassessment |
|---|---|---|---|
| Critical | Enhanced assessment | Monthly | Every 12 months |
| High | Comprehensive assessment | Quarterly | Every 12 months |
| Medium | Standard risk-based assessment | Semiannually | Every 24 months |
| Low | Streamlined assessment | Annually | Every 36 months |

Reassessment intervals shall be measured from the qualifying assessment completion date.

All tiers remain subject to event-driven reassessment.

Applicable regulatory, contractual, or risk-specific requirements may require more frequent evaluation.

The stricter applicable requirement shall govern.

## 21. Control Effectiveness Methodology

### RAM-028 - Control Effectiveness Scale

Applicable controls shall be evaluated using documented implementation and effectiveness criteria.

| Control Rating | Effectiveness Factor |
|---|---:|
| Ineffective | 0.00 |
| Weak | 0.25 |
| Partially Effective | 0.50 |
| Largely Effective | 0.75 |
| Effective | 1.00 |

Controls that are not implemented or not verified shall not receive unsupported effectiveness credit.

Not Applicable controls shall be excluded only where non-applicability is justified.

### Control Evaluation Dimensions

The proposed control effectiveness score shall consider:

| Evaluation Dimension | Proposed Weight |
|---|---:|
| Control Design | 25% |
| Control Implementation | 35% |
| Operating Effectiveness | 40% |
| Total | 100% |

Raw Control Effectiveness =
(Design Factor x 0.25)
+ (Implementation Factor x 0.35)
+ (Operating Effectiveness Factor x 0.40)

A control confirmed as not implemented shall receive zero overall effectiveness credit regardless of design quality.

The detailed Control Effectiveness Model shall establish evidence requirements and individual rating criteria.

## 22. Evidence Confidence

### RAM-029 - Evidence Quality Adjustment

Evidence quality shall influence the amount of risk reduction credit assigned to a control.

| Evidence Confidence | Proposed Factor |
|---|---:|
| No Reliable Evidence | 0.00 |
| Low Confidence | 0.25 |
| Moderate Confidence | 0.50 |
| High Confidence | 0.75 |
| Strong Confidence | 1.00 |

Evidence confidence shall consider:

- Relevance.
- Reliability.
- Completeness.
- Recency.
- Independence.
- Service scope.
- Identified exceptions.
- Supporting validation.

Evidence-Adjusted Control Effectiveness =
Raw Control Effectiveness x Evidence Confidence Factor

Example:

Raw Control Effectiveness = 0.80

Evidence Confidence Factor = 0.75

Evidence-Adjusted Control Effectiveness = 0.60

The proposed adjustment prevents unsupported vendor assertions from receiving the same credit as sufficiently validated control evidence.

Insufficient evidence shall also remain visible as assessment uncertainty.

## 23. Domain Control Effectiveness

### RAM-030 - Control Aggregation

Controls shall be mapped to applicable risk domains.

Each applicable control shall have a documented relative weight within the associated domain.

Domain Control Effectiveness =
Sum of (Evidence-Adjusted Control Effectiveness x Control Weight)
/
Sum of Applicable Control Weights

The resulting domain control effectiveness factor shall range from 0 to 1.

Where material applicable controls remain unassessed, the application may produce a preliminary conservative result but shall not issue a final assessment conclusion.

Unimplemented controls shall receive zero effectiveness credit.

Mandatory controls shall remain subject to separate gate evaluation.

## 24. Residual Risk Calculation

### RAM-031 - Domain-Level Residual Risk

Residual risk shall be calculated at the risk domain level.

Residual Domain Score =
Inherent Domain Score x
(1 - (Domain Control Effectiveness x Maximum Mitigation Factor))

For this calculation, the inherent domain score shall use its normalized 0-to-100 value.

### Proposed Maximum Mitigation Factor

Maximum Mitigation Factor = 0.80

The maximum mitigation factor limits the amount of modeled risk reduction attributable to control effectiveness.

Even where control effectiveness is rated at 100%, the model retains 20% of the calculated inherent exposure.

This is a proposed modeling safeguard rather than an empirically established probability of loss.

### Illustrative Calculation

Normalized Inherent Domain Score = 100

Domain Control Effectiveness = 0.75

Maximum Mitigation Factor = 0.80

Residual Domain Score = 100 x (1 - (0.75 x 0.80))

Residual Domain Score = 40

This calculation represents the remaining modeled exposure for the applicable risk domain.

## 25. Overall Residual Risk Score

### RAM-032 - Aggregate Residual Risk

Overall Residual Risk Score =
Sum of (Residual Domain Score x Applicable Domain Weight)
/
Sum of Applicable Domain Weights

The same applicable domain population and weights used for inherent risk shall be used for residual risk.

The calculated score shall range from 0 to 100.

The preliminary residual risk rating shall use the thresholds established in RAM-022.

The application shall distinguish:

- Numerical residual risk score.
- Calculated residual risk rating.
- Governed residual risk rating.
- Applicable mandatory control failures.
- Assessment uncertainty.
- Risk treatment recommendation.
- Activation eligibility.

Risk scores represent relative assessment indicators, not monetary loss estimates or probabilities of adverse events.

## 26. Material Domain Risk Floors

### RAM-033 - Aggregate Score Safeguards

Weighted aggregate scores may conceal severe exposure within an individual risk domain.

The proposed methodology shall therefore apply the following safeguards:

| Condition | Proposed Minimum Governed Residual Rating |
|---|---|
| Any applicable residual domain score of 80 or greater | High |
| Two or more applicable residual domain scores of 80 or greater | Critical |
| A single domain score requiring mandatory critical escalation under an approved rule | Critical |

The governed residual risk rating shall be the highest applicable rating resulting from:

- Numerical residual risk calculation.
- Material domain risk floors.
- Applicable mandatory residual risk override rules.
- Authorized upward risk override.

The original numerical score shall remain unchanged and visible.

These safeguards shall be evaluated through scenario testing before approval.

## 27. Mandatory Control Gate Evaluation

### RAM-034 - Independent Governance Validation

The application shall evaluate the mandatory control gates established in the TPRM Operating Standard.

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
| MCG-009 | Required critical-service resilience arrangements |
| MCG-010 | Authorized risk treatment decision |
| MCG-011 | Valid exception authorization |
| MCG-012 | Required contractual approval |

Mandatory gate outcomes shall include:

- Satisfied.
- Failed.
- Pending.
- Not Applicable.
- Permitted Exception Authorized.

A permitted exception shall not be represented as successful control implementation.

Any unresolved applicable activation-blocking gate shall prevent standard vendor activation.

Exception eligibility shall follow the governing policy, operating standard, Delegation of Authority, and Exception Management Procedure.

Non-waivable obligations shall not be overridden.

A favorable numerical risk score shall not eliminate an applicable gate failure.

## 28. Risk Overrides

### RAM-035 - Controlled Professional Judgment

The methodology shall support authorized risk overrides where the numerical result does not adequately represent identified exposure.

Each override shall include:

- Original calculated score.
- Original calculated rating.
- Proposed governed rating.
- Override direction.
- Business and technical rationale.
- Supporting evidence.
- Applicable governance authority.
- Independent review.
- Effective date.
- Methodology version.

Upward overrides may be used to reflect material risks not adequately captured by the scoring model.

Downward adjustments shall require correction or documented validation of the underlying assessment inputs or an explicitly authorized methodology mechanism.

Overrides shall not bypass mandatory control gates or non-waivable obligations.

## 29. Risk Treatment Recommendations

### RAM-036 - Proposed Decision Support

| Residual Risk | Proposed Treatment Approach |
|---|---|
| Low | Standard treatment and documented risk decision where required |
| Medium | Documented mitigation or authorized acceptance |
| High | Prioritized remediation and executive-level acceptance where eligible |
| Critical | Immediate escalation and enhanced treatment evaluation |

Available treatment options include:

- Mitigate.
- Avoid.
- Transfer.
- Accept.

The application may recommend a treatment workflow.

It shall not independently accept residual risk or authorize vendor activation.

## 30. Risk Acceptance Authority and Duration

### RAM-037 - Approval Requirements

| Residual Risk | Minimum Approval Authority | Maximum Acceptance Period |
|---|---|---:|
| Low | Delegated Business Risk Owner | 365 days |
| Medium | Authorized Business Risk Approver | 180 days |
| High | Designated Executive Risk Approver | 90 days |
| Critical | Executive Risk Management Committee or higher authorized body | 30 days |

These limits shall follow the approved Delegation of Authority and Risk Acceptance Standard.

The stricter applicable control-specific, regulatory, exception, or business governance requirement shall apply.

Approval durations shall be measured in calendar days.

Risk acceptance shall not change the calculated risk score.

Non-waivable violations shall remain ineligible for ordinary risk acceptance.

## 31. Assessment Quality Assurance

### RAM-038 - Independent Review

Assessment quality reviews shall evaluate:

- Completeness of assessment inputs.
- Appropriate domain applicability.
- Response-to-score mapping.
- Correct application of weights.
- Control effectiveness conclusions.
- Evidence confidence.
- Numerical calculation accuracy.
- Business criticality designation.
- Mandatory gate outcomes.
- Risk overrides.
- Risk treatment recommendations.
- Methodology version.
- Applicable segregation of duties.

### Proposed Review Coverage

| Vendor Tier | Minimum Secondary Review Coverage |
|---|---:|
| Critical | 100% |
| High | 100% |
| Medium | 20% |
| Low | 10% |

Material risk acceptances and applicable mandatory control failures shall receive required review regardless of sampling coverage.

A reviewer shall not independently review their own work where independent review is required.

## 32. Model Calibration and Sensitivity Analysis

### RAM-039 - Methodology Validation

The risk scoring model shall be evaluated before simulated approval.

Validation activities shall include:

- Confirming that domain weights total 100%.
- Confirming that all scores remain within approved ranges.
- Testing threshold boundary conditions.
- Evaluating the effects of domain weight changes.
- Testing extreme and low-risk scenarios.
- Evaluating mandatory control failures.
- Testing missing assessment information.
- Evaluating approved non-applicability.
- Testing business criticality overrides.
- Evaluating evidence confidence adjustments.
- Comparing calculated outcomes with independent professional judgment.
- Evaluating the effects of the maximum mitigation factor.
- Testing material domain risk floors.
- Evaluating potential duplication of risk exposure across domains.

The synthetic pilot dataset shall contain 25 service relationships.

The proposed distribution target is:

| Vendor Tier | Planned Pilot Relationships |
|---|---:|
| Critical | 5 |
| High | 8 |
| Medium | 7 |
| Low | 5 |
| Total | 25 |

The intended distribution shall support balanced scenario coverage.

Calculated results shall not be manipulated solely to achieve the target distribution.

Discrepancies between expected and calculated classifications shall be documented and investigated.

## 33. Risk Scoring Configuration Governance

### RAM-040 - Configuration Management

The proposed application shall maintain controlled configuration for:

- Risk domains.
- Domain weights.
- Question weights.
- Response scoring.
- Risk classification thresholds.
- Business criticality factors.
- Mandatory criticality criteria.
- Control effectiveness factors.
- Evidence confidence factors.
- Maximum mitigation factor.
- Material domain risk floors.
- Mandatory control gate rules.
- Approval authority references.
- Monitoring and reassessment requirements.

A single authoritative source shall govern each shared configuration rule.

Material configuration changes shall require appropriate methodology approval, technical change authorization, and validation.

Historical assessment records shall retain the applicable methodology and configuration version.

## 34. Proposed Machine-Readable Configuration

The following YAML illustrates selected methodology parameters.

```yaml
methodology_version: "1.0"
configuration_status: "proposed"

risk_scale:
  minimum_response: 1
  maximum_response: 5
  minimum_normalized_score: 0
  maximum_normalized_score: 100

domain_weights:
  cybersecurity: 20
  data_privacy: 15
  operational: 10
  regulatory_compliance: 10
  information_technology: 10
  business_continuity: 10
  financial: 5
  contractual: 5
  fourth_party: 5
  concentration: 4
  artificial_intelligence: 3
  reputational: 3

risk_thresholds:
  low: 0
  medium: 35
  high: 60
  critical: 80

criticality_weights:
  business_interruption: 30
  critical_service_dependency: 25
  customer_financial_impact: 15
  vendor_substitutability: 15
  recovery_time_sensitivity: 10
  dependency_concentration: 5

control_dimension_weights:
  design: 0.25
  implementation: 0.35
  operating_effectiveness: 0.40

control_effectiveness_factors:
  ineffective: 0.00
  weak: 0.25
  partially_effective: 0.50
  largely_effective: 0.75
  effective: 1.00

evidence_confidence_factors:
  none: 0.00
  low: 0.25
  moderate: 0.50
  high: 0.75
  strong: 1.00

residual_risk:
  maximum_mitigation_factor: 0.80

  domain_risk_floors:
    severe_domain_threshold: 80
    single_severe_domain_minimum: high
    multiple_severe_domains_minimum: critical
    multiple_severe_domains_count: 2

validation:
  require_positive_applicable_weight: true
  require_complete_mandatory_responses: true
  require_documented_non_applicability: true
  prohibit_unsupported_control_credit: true
  prohibit_unimplemented_control_credit: true
  classify_using_unrounded_score: true
  display_decimal_places: 2
  preserve_configuration_version: true

governance:
  evaluate_mandatory_gates_separately: true
  require_authorized_risk_decision: true
  require_separate_activation_approval: true
  allow_automatic_risk_acceptance: false
```

This configuration is illustrative.

A dedicated controlled YAML file shall be developed as a separate technical deliverable.

## 35. Risk Assessment Data Requirements

### RAM-041 - Minimum Assessment Records

The proposed application shall maintain:

| Data Element | Purpose |
|---|---|
| vendor_id | Identifies the third-party organization |
| service_id | Identifies the assessed service relationship |
| assessment_id | Identifies the assessment record |
| assessment_type | Initial, periodic, or event-driven assessment |
| business_owner_id | Identifies accountable relationship ownership |
| assessor_id | Identifies assessment personnel |
| reviewer_id | Identifies applicable secondary reviewer |
| methodology_version | Identifies applicable scoring methodology |
| configuration_version | Identifies applicable configuration |
| domain_responses | Stores inherent risk assessment responses |
| inherent_risk_score | Stores calculated inherent risk |
| inherent_risk_rating | Stores inherent risk classification |
| criticality_score | Stores calculated business criticality |
| criticality_rating | Stores governed business criticality |
| vendor_tier | Stores assigned oversight classification |
| control_assessments | References applicable control evaluations |
| evidence_confidence | Stores supporting evidence quality conclusions |
| residual_risk_score | Stores calculated residual exposure |
| calculated_residual_rating | Stores numerical rating |
| governed_residual_rating | Stores rating after applicable governance rules |
| mandatory_gate_results | Stores applicable gate outcomes |
| assessment_status | Stores current assessment workflow state |
| assessment_uncertainty | Stores unresolved assessment limitations |
| risk_treatment | Stores recommended or authorized treatment |
| completion_date | Stores qualifying assessment completion date |
| next_assessment_date | Stores scheduled reassessment |

The Vendor Inventory Data Dictionary and subsequent application data model shall establish precise field types, permitted values, mandatory fields, and referential integrity requirements.

## 36. Illustrative Vendor Assessment

### Case Study - Vertex Payment Systems

| Attribute | Illustrative Value |
|---|---|
| Vendor ID | VND-000004 |
| Service ID | SVC-000004 |
| Vendor | Vertex Payment Systems |
| Service | Payment processing support |
| Assessment Type | Initial Assessment |
| Inherent Risk Score | 68.50 |
| Inherent Risk Rating | High |
| Business Criticality Score | 85.00 |
| Business Criticality Rating | Critical |
| Vendor Governance Tier | Critical |

For this simplified example, assume every applicable risk domain has an evidence-adjusted control effectiveness factor of 0.75.

Maximum Mitigation Factor = 0.80

Overall Residual Risk =
68.50 x (1 - (0.75 x 0.80))

Overall Residual Risk = 27.40

Calculated Residual Risk Rating = Low

Assuming no applicable domain risk floor or residual risk override is triggered:

Governed Residual Risk Rating = Low

Vendor Governance Tier = Critical

The relationship remains subject to Critical vendor oversight requirements.

A Low residual risk rating does not eliminate applicable assessment, contractual, resilience, risk treatment, or activation approval requirements.

This example uses synthetic inputs and a simplifying assumption for demonstration.

Actual assessments shall calculate residual risk independently for each applicable domain.

## 37. Proposed Risk Scoring Test Scenarios

| Test ID | Scenario | Expected Result |
|---|---|---|
| RAM-TC-001 | Domain weights total 100 | Configuration validation passes |
| RAM-TC-002 | Domain weights total 95 | Configuration validation fails |
| RAM-TC-003 | Response score equals 1 | Normalized score equals 0 |
| RAM-TC-004 | Response score equals 5 | Normalized score equals 100 |
| RAM-TC-005 | Response score equals 6 | Input rejected |
| RAM-TC-006 | Response score equals 0 | Input rejected |
| RAM-TC-007 | All applicable domain scores equal 1 | Inherent score equals 0 |
| RAM-TC-008 | All applicable domain scores equal 5 | Inherent score equals 100 |
| RAM-TC-009 | Numerical score equals 34.99 | Low |
| RAM-TC-010 | Numerical score equals 35 | Medium |
| RAM-TC-011 | Numerical score equals 60 | High |
| RAM-TC-012 | Numerical score equals 80 | Critical |
| RAM-TC-013 | Required assessment question unanswered | Final assessment blocked |
| RAM-TC-014 | Approved non-applicable domain excluded | Remaining weights normalized |
| RAM-TC-015 | All applicable domain weights equal zero | Calculation rejected |
| RAM-TC-016 | Low inherent risk and Critical criticality | Vendor tier equals Critical |
| RAM-TC-017 | Mandatory criticality criterion applies | Vendor tier equals Critical |
| RAM-TC-018 | Raw control effectiveness 0.80 and evidence confidence 0.75 | Adjusted effectiveness equals 0.60 |
| RAM-TC-019 | Control confirmed not implemented | Effectiveness credit equals 0 |
| RAM-TC-020 | No reliable evidence | Evidence-adjusted effectiveness equals 0 |
| RAM-TC-021 | Inherent domain score 100 and effectiveness 0.75 | Residual domain score equals 40 |
| RAM-TC-022 | Inherent score 100 and effectiveness 1 | Residual domain score equals 20 |
| RAM-TC-023 | Control effectiveness equals zero | Residual domain score equals inherent domain score |
| RAM-TC-024 | One residual domain score equals 80 | Governed rating at least High |
| RAM-TC-025 | Two residual domain scores equal 80 | Governed rating equals Critical |
| RAM-TC-026 | Mandatory gate fails despite Low calculated residual risk | Standard activation blocked |
| RAM-TC-027 | Non-waivable requirement is unsatisfied | Ordinary risk acceptance prohibited |
| RAM-TC-028 | Risk acceptance approved | Numerical risk score remains unchanged |
| RAM-TC-029 | Residual risk falls from High to Low | Critical vendor tier remains unchanged |
| RAM-TC-030 | Identical inputs and configuration version | Identical calculation output |
| RAM-TC-031 | Required independent reviewer is original assessor | Independent review prevented |
| RAM-TC-032 | Unauthorized methodology change attempted | Change authorization fails |
| RAM-TC-033 | Score of 59.999 is displayed as 60.00 | Classification remains Medium |
| RAM-TC-034 | Control effectiveness exceeds 1 | Input rejected |
| RAM-TC-035 | Historical assessment uses previous configuration | Original configuration reference preserved |

These tests represent proposed validation requirements.

No successful execution results are claimed at this stage.

## 38. Model Limitations

The proposed risk scoring methodology has the following limitations:

- Risk weights reflect organizational judgment.
- Numerical ratings depend on the quality of assessment inputs.
- Weighted scoring may simplify complex risk relationships.
- Different risk domains may contain correlated exposures.
- Evidence confidence ratings may involve professional judgment.
- Control effectiveness factors are illustrative rather than statistically calibrated.
- The maximum mitigation factor is a proposed modeling assumption.
- Risk scores do not directly quantify financial loss probability.
- Synthetic assessment data cannot establish real-world predictive accuracy.
- Regulatory and contractual obligations may require evaluation outside the numerical model.

The methodology shall support professional decision-making rather than replace it.

Model limitations and assessment uncertainty shall remain visible to relevant stakeholders.

## 39. Requirements Traceability

| Methodology Component | Related Requirements |
|---|---|
| Inherent risk assessment | POL-003, STD-006, FR-017 to FR-023 |
| Business criticality | STD-005 |
| Vendor classification | POL-004, STD-007, STD-008 |
| Due diligence | POL-005, STD-009 to STD-014 |
| Baseline security controls | STD-015 |
| Mandatory control gates | STD-016 |
| Control effectiveness | POL-006, STD-017 |
| Residual risk assessment | POL-007, STD-018 |
| Risk treatment | POL-008 |
| Risk acceptance | POL-010, STD-023, STD-024 |
| Risk approval authority | DOA-016 |
| Exception management | POL-011, STD-042 |
| Continuous monitoring | POL-014, STD-025 |
| Reassessment | POL-015, STD-026 to STD-028 |
| Quality assurance | POL-022, STD-037 |
| Controlled automation | POL-024, STD-040, STD-041 |
| Authorized human decisions | SR-012 |

Traceability references shall be reconciled against the governing requirements catalog before implementation.

## 40. Methodology Governance and Review

The TPRM Program Lead and Enterprise Risk Management shall coordinate methodology maintenance.

Review shall occur:

- At least annually.
- Following material changes in enterprise risk appetite.
- Following significant third-party incidents.
- Following changes in applicable regulatory requirements.
- Following significant assessment inconsistencies.
- Following material model validation failures.
- Following material changes in technology or business services.
- Following significant audit findings.

Material scoring changes shall require authorized methodology approval.

GRC Engineering shall not independently modify approved risk thresholds or governance rules.

## 41. Approval and Authorization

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

## 42. Document Revision History

| Version | Author | Description |
|---|---|---|
| 1.0 | Motunrayo Bamiro | Initial quantitative risk assessment methodology and proposed scoring architecture |

---

## Portfolio Disclaimer

This document is part of an independent professional cybersecurity portfolio developed for Nexora Financial Group, a fictional financial services organization.

All risk weights, scoring thresholds, control effectiveness factors, criticality criteria, evidence confidence factors, assessment scenarios, and numerical models are proposed and simulated.

The methodology does not represent an approved corporate risk model, statistically validated loss prediction model, regulatory certification, or completed production application.

No confidential employer information, proprietary risk models, actual vendor assessments, or production data are included.

---

**Developed by Motunrayo Bamiro, CISA**

Cybersecurity Governance | Quantitative Risk Assessment | Third-Party Risk Management | GRC Engineering | Compliance Automation
