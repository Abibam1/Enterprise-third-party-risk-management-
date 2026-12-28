# Nexora Financial Group
## Enterprise Vendor Criticality Model

---

## 1. Document Control

| Attribute | Details |
|---|---|
| Document ID | NFG-TPRM-VCM-001 |
| Document Title | Enterprise Vendor Criticality Model |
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
- [Enterprise TPRM Policy](../02-policies-and-procedures/tprm-policy.md)
- [TPRM Operating Standard](../02-policies-and-procedures/tprm-operating-standard.md)
- [TPRM Standard Operating Procedures](../02-policies-and-procedures/tprm-operating-procedures.md)
- [Delegation of Authority](../02-policies-and-procedures/delegation-of-authority.md)
- [RACI Matrix](../02-policies-and-procedures/raci-matrix.md)

## 2. Purpose

This model establishes a standardized methodology for determining the business criticality of third-party service relationships across Nexora Financial Group.

Vendor criticality shall reflect the organization's operational dependency on a third-party service and the potential consequences of service disruption, degradation, or unavailability.

The model supports risk-based oversight, due diligence prioritization, operational resilience planning, concentration risk management, continuous monitoring, and periodic reassessment.

It also establishes quantitative business rules for the proposed TPRM application.

## 3. Objectives

- Establish consistent business criticality assessment criteria.
- Identify third-party dependencies supporting critical business services.
- Quantify operational and financial dependency.
- Evaluate vendor substitutability.
- Assess recovery time sensitivity.
- Identify material concentration risk.
- Establish mandatory criticality designation criteria.
- Determine appropriate vendor oversight requirements.
- Support operational resilience and contingency planning.
- Enable automated and reproducible criticality calculations.
- Prevent inappropriate reduction of vendor oversight.
- Maintain traceable criticality decisions.

## 4. Scope

The model applies to all in-scope third-party service relationships, including:

- Cloud infrastructure providers.
- Financial transaction processors.
- Payment service providers.
- Clearing and settlement technology providers.
- Managed technology services.
- Software-as-a-Service providers.
- Data processing providers.
- Telecommunications providers.
- Artificial intelligence services.
- Professional service providers.
- Operational support providers.
- Material subcontractor dependencies.

Criticality shall primarily be assessed at the service relationship level.

Different services provided by the same vendor may have different criticality classifications.

## 5. Criticality Governance Principles

| ID | Requirement |
|---|---|
| VCM-001 | Business criticality shall remain distinct from inherent and residual risk. |
| VCM-002 | Criticality shall be evaluated at the service relationship level. |
| VCM-003 | Business owners shall provide relevant dependency and impact information. |
| VCM-004 | Criticality conclusions shall be supported by documented evidence. |
| VCM-005 | Missing dependency information shall not automatically result in Low criticality. |
| VCM-006 | Mandatory criticality criteria shall override lower calculated classifications. |
| VCM-007 | Effective cybersecurity controls shall not independently reduce business criticality. |
| VCM-008 | Risk acceptance shall not independently reduce business criticality. |
| VCM-009 | Classification overrides shall require authorized review. |
| VCM-010 | Material service changes shall trigger criticality reevaluation. |
| VCM-011 | Criticality calculations shall be reproducible. |
| VCM-012 | Model configuration shall remain version controlled. |

## 6. Key Definitions

| Term | Definition |
|---|---|
| Business Criticality | Importance of a third-party service to organizational operations and objectives. |
| Critical Business Service | Business service whose disruption may cause intolerable organizational or stakeholder impact. |
| Impact Tolerance | Maximum disruption or impact an organization is prepared to tolerate for a business service. |
| Business Impact Analysis | Structured evaluation of the consequences of business disruption. |
| Recovery Time Objective | Target time within which a service or system should be restored following disruption. |
| Recovery Point Objective | Target point in time to which information must be recoverable following disruption. |
| Substitutability | Ability to replace a service provider or service capability within required constraints. |
| Concentration Risk | Exposure arising from reliance on common providers, infrastructure, locations, or dependencies. |
| Mandatory Criticality Criterion | Approved condition requiring a Critical designation regardless of the calculated score. |
| Vendor Governance Tier | Classification determining applicable third-party oversight requirements. |

## 7. Distinction Between Risk and Criticality

| Assessment Dimension | Primary Question |
|---|---|
| Inherent Risk | What exposure exists before considering controls? |
| Business Criticality | How dependent is the organization on the service? |
| Control Effectiveness | How effectively do implemented controls address exposure? |
| Residual Risk | What exposure remains after considering verified controls? |
| Vendor Governance Tier | What level of oversight is required? |
| Mandatory Control Gates | Are applicable governance requirements satisfied? |

A third-party service may have Critical business importance and Low residual risk.

Strong security controls reduce modeled risk exposure but do not eliminate organizational dependency on the service.

## 8. Criticality Assessment Architecture

```mermaid
flowchart TD
    A[Third-Party Service Relationship] --> B[Business Dependency Assessment]
    B --> C[Validate Supporting Information]
    C --> D[Score Six Criticality Factors]
    D --> E[Calculate Weighted Criticality Score]
    E --> F[Determine Calculated Criticality Rating]
    F --> G{Mandatory Criticality Criterion Applies?}
    G -->|Yes| H[Governed Criticality Critical]
    G -->|No| I[Retain Calculated Rating]
    H --> J[Combine With Inherent Risk Rating]
    I --> J
    J --> K[Determine Preliminary Vendor Tier]
    K --> L[Independent Review and Authorized Overrides]
    L --> M[Final Vendor Governance Tier]
    M --> N[Due Diligence and Monitoring Requirements]
```

The architecture represents the proposed target classification process.

Vendor activation shall remain subject to separate governance requirements.

## 9. Criticality Assessment Factors

### VCM-013 - Weighted Criticality Model

| Factor ID | Criticality Factor | Weight |
|---|---|---:|
| CF-001 | Business Interruption Impact | 30% |
| CF-002 | Critical Business Service Dependency | 25% |
| CF-003 | Customer and Financial Impact | 15% |
| CF-004 | Vendor Substitutability Difficulty | 15% |
| CF-005 | Recovery Time Sensitivity | 10% |
| CF-006 | Dependency Concentration | 5% |
| Total | Business Criticality | 100% |

### Weighting Rationale

Business interruption impact and critical business service dependency receive the highest proposed weights because continued delivery of financial services is a primary organizational concern.

Customer and financial impact evaluates the consequences of service disruption for stakeholders and business performance.

Vendor substitutability evaluates the organization's ability to transition to an alternative service provider.

Recovery time sensitivity evaluates how quickly disruption becomes operationally significant.

Dependency concentration evaluates the relationship's contribution to shared or systemic dependencies.

These weights are proposed internal modeling decisions and shall be validated through synthetic assessment scenarios.

## 10. Criticality Scoring Scale

### VCM-014 - Factor Response Scale

Each criticality factor shall receive a score from 1 to 5.

| Score | Dependency Level | Interpretation |
|---:|---|---|
| 1 | Minimal | Limited business dependency |
| 2 | Low | Manageable dependency |
| 3 | Moderate | Meaningful operational dependency |
| 4 | High | Significant organizational dependency |
| 5 | Severe | Extensive or potentially intolerable dependency |

Scores shall be assigned using documented business impact information and the factor-specific criteria established below.

All six factors shall be assessed for the initial prototype.

Unknown or unsupported responses shall prevent final criticality classification.

## 11. Factor CF-001 - Business Interruption Impact

### Weight: 30%

Assessment question:

What would be the operational impact if the third-party service became unavailable?

| Score | Scoring Criteria |
|---:|---|
| 1 | Negligible disruption with routine activities continuing normally. |
| 2 | Limited departmental disruption manageable through routine alternatives. |
| 3 | Meaningful disruption requiring temporary operational workarounds. |
| 4 | Significant disruption affecting multiple business activities or essential operations. |
| 5 | Severe disruption resulting in inability to deliver critical business services or potentially intolerable enterprise impact. |

Supporting information may include:

- Business impact analysis.
- Affected business processes.
- Operational dependency mapping.
- Available manual workarounds.
- Business continuity plans.
- Documented impact tolerances.

## 12. Factor CF-002 - Critical Business Service Dependency

### Weight: 25%

Assessment question:

To what extent does an identified critical business service depend on the third-party relationship?

| Score | Scoring Criteria |
|---:|---|
| 1 | No dependency on identified critical business services. |
| 2 | Indirect dependency with limited operational significance. |
| 3 | Meaningful supporting dependency with viable alternatives. |
| 4 | Material dependency supporting delivery of a critical business service. |
| 5 | Direct essential dependency where service loss may prevent delivery within approved impact tolerances. |

Supporting information may include:

- Critical business service inventory.
- Business service dependency maps.
- Process ownership records.
- Operational resilience assessments.
- Business impact analysis.

## 13. Factor CF-003 - Customer and Financial Impact

### Weight: 15%

Assessment question:

What customer and financial consequences could result from service disruption?

| Score | Scoring Criteria |
|---:|---|
| 1 | Negligible customer impact or financial consequence. |
| 2 | Limited impact manageable within routine operating activities. |
| 3 | Meaningful customer inconvenience or financial exposure requiring management attention. |
| 4 | Significant customer disruption or material financial exposure. |
| 5 | Severe customer harm, substantial financial exposure, or potentially intolerable business consequences. |

Where customer and financial impacts differ materially, the higher applicable impact level shall be considered.

Financial materiality shall be evaluated against the organization's applicable approved financial impact criteria.

This model does not establish corporate financial loss thresholds.

## 14. Factor CF-004 - Vendor Substitutability Difficulty

### Weight: 15%

Assessment question:

How difficult would it be to replace the third-party service within required business recovery constraints?

| Score | Scoring Criteria |
|---:|---|
| 1 | Multiple viable alternatives exist with minimal transition effort. |
| 2 | Replacement is readily achievable with limited transition activities. |
| 3 | Replacement requires meaningful migration, configuration, or contractual activities. |
| 4 | Limited viable alternatives exist and replacement requires substantial transition effort. |
| 5 | No viable substitute can be implemented within the required recovery period or acceptable impact tolerance. |

Supporting information may include:

- Alternative provider analysis.
- Contractual exit provisions.
- Data portability capabilities.
- Technology migration requirements.
- Replacement implementation timelines.
- Vendor-specific technology dependencies.
- Tested contingency arrangements.

The factor evaluates replacement difficulty rather than vendor quality.

## 15. Factor CF-005 - Recovery Time Sensitivity

### Weight: 10%

Assessment question:

How quickly would third-party service disruption become materially unacceptable to the organization?

| Score | Illustrative Disruption Tolerance |
|---:|---|
| 1 | Greater than 168 hours |
| 2 | Greater than 72 hours and up to 168 hours |
| 3 | Greater than 24 hours and up to 72 hours |
| 4 | Greater than 4 hours and up to 24 hours |
| 5 | 4 hours or less |

The applicable disruption tolerance shall be supported by business impact information.

The scoring bands are proposed internal model parameters.

They do not establish universal recovery objectives or regulatory requirements.

Vendor-reported recovery capabilities shall be evaluated separately during operational resilience due diligence.

A vendor's ability to recover quickly shall not independently change the business service's required recovery time.

## 16. Factor CF-006 - Dependency Concentration

### Weight: 5%

Assessment question:

To what extent does the relationship contribute to material shared or concentrated dependencies?

| Score | Scoring Criteria |
|---:|---|
| 1 | Limited dependency with readily available independent alternatives. |
| 2 | Minor shared dependency with manageable exposure. |
| 3 | Meaningful reliance on common technology or service providers. |
| 4 | Significant shared dependency across multiple business services or vendors. |
| 5 | Material systemic concentration with limited independent alternatives. |

Assessment considerations include:

- Common cloud infrastructure.
- Shared data center locations.
- Common subcontractors.
- Shared technology platforms.
- Geographic concentration.
- Shared network infrastructure.
- Common critical service providers.

Individual relationship scoring shall not replace enterprise-level concentration risk analysis.

## 17. Criticality Calculation Formula

### VCM-015 - Weighted Normalized Calculation

Each factor score shall be normalized from a 1-to-5 scale to a 0-to-100 scale.

Normalized Factor Score = ((Factor Score - 1) / 4) x 100

| Raw Factor Score | Normalized Score |
|---:|---:|
| 1 | 0 |
| 2 | 25 |
| 3 | 50 |
| 4 | 75 |
| 5 | 100 |

Overall Criticality Score =
Sum of (Normalized Factor Score x Factor Weight)
/
Sum of Factor Weights

All six factor weights shall total 100%.

The final criticality score shall range from 0 to 100.

The original unrounded score shall be used for rating determination.

Displayed scores may be rounded to two decimal places.

## 18. Criticality Classification Thresholds

### VCM-016 - Numerical Rating

| Criticality Rating | Score Range |
|---|---|
| Low | 0 to below 35 |
| Medium | 35 to below 60 |
| High | 60 to below 80 |
| Critical | 80 to 100 |

These thresholds are consistent with the Enterprise Risk Assessment Methodology.

A score of zero represents minimum modeled dependency rather than proof that business disruption is impossible.

## 19. Illustrative Criticality Calculation

### Case Study - Apex Cloud Solutions

| Factor | Weight | Raw Score | Normalized Score | Contribution |
|---|---:|---:|---:|---:|
| Business Interruption Impact | 30% | 5 | 100 | 30.00 |
| Critical Business Service Dependency | 25% | 5 | 100 | 25.00 |
| Customer and Financial Impact | 15% | 4 | 75 | 11.25 |
| Vendor Substitutability Difficulty | 15% | 4 | 75 | 11.25 |
| Recovery Time Sensitivity | 10% | 5 | 100 | 10.00 |
| Dependency Concentration | 5% | 3 | 50 | 2.50 |
| Total | 100% | | | 90.00 |

Calculated Criticality Score: 90.00

Calculated Criticality Rating: Critical

The assessment represents fictional inputs for demonstration.

It does not represent a completed vendor assessment.

## 20. Mandatory Criticality Criteria

### VCM-017 - Mandatory Designation Rules

The following proposed criteria shall establish a Critical designation regardless of the numerical criticality score when confirmed through authorized review.

| Criterion ID | Mandatory Criticality Condition |
|---|---|
| MCC-001 | Direct dependency of an identified critical business service where disruption would exceed approved impact tolerance. |
| MCC-002 | Material dependency on a service without a viable substitute within the required recovery period. |
| MCC-003 | Explicit Critical designation required by an applicable regulatory or enterprise governance determination. |

Mandatory criteria shall be evaluated using one of the following outcomes:

- applies
- does_not_apply
- unknown

An unknown criterion shall require additional evaluation.

An unknown mandatory criterion shall not automatically be interpreted as does not apply.

Where any mandatory criterion applies, governed criticality shall be Critical.

The original calculated score and numerical rating shall remain visible.

The initial vendor inventory field critical_service_dependency shall serve as a screening input rather than conclusive evidence that a mandatory criterion applies.

## 21. Mandatory Criticality Override Example

Assume a fictional service receives the following assessment results:

| Attribute | Illustrative Result |
|---|---|
| Calculated Criticality Score | 65.00 |
| Calculated Criticality Rating | High |
| Mandatory Criterion | MCC-002 |
| Criterion Outcome | Applies |
| Governed Criticality Rating | Critical |

The service shall receive a Critical designation even though its calculated numerical score falls within the High range.

The reason for mandatory designation shall remain traceable.

## 22. Vendor Governance Tier Determination

### VCM-018 - Combined Classification Rule

The preliminary vendor governance tier shall be the higher of:

- Calculated inherent risk rating.
- Governed business criticality rating.

The model shall use the following relative rating order:

Low = 1

Medium = 2

High = 3

Critical = 4

### Classification Matrix

| Inherent Risk | Low Criticality | Medium Criticality | High Criticality | Critical Criticality |
|---|---|---|---|---|
| Low | Low | Medium | High | Critical |
| Medium | Medium | Medium | High | Critical |
| High | High | High | High | Critical |
| Critical | Critical | Critical | Critical | Critical |

The final governance tier shall reflect applicable authorized classification overrides.

Residual risk shall not be used to automatically reduce the governance tier.

## 23. Relationship-Level and Vendor-Level Classification

### VCM-019 - Classification Aggregation

Individual service relationships shall retain their own:

- Inherent risk score.
- Business criticality score.
- Governed criticality rating.
- Vendor governance tier.
- Residual risk score.
- Governed residual risk rating.
- Assessment schedule.
- Mandatory control gate outcomes.

For enterprise inventory reporting, the proposed vendor-level summary tier shall be the highest governance tier among its in-scope service relationships.

Vendor-level aggregation shall not overwrite individual relationship classifications.

### Illustrative Example

| Vendor | Service Relationship | Illustrative Service Tier |
|---|---|---|
| Apex Cloud Solutions | Enterprise Cloud Hosting | Critical |
| Apex Cloud Solutions | Development Sandbox | Medium |

Proposed Vendor-Level Summary Tier: Critical

Both relationships shall retain their independent assessment requirements.

## 24. Criticality-Based Oversight Requirements

### VCM-020 - Governance Tier Requirements

| Vendor Tier | Assessment Depth | Monitoring Frequency | Reassessment Interval |
|---|---|---|---|
| Critical | Enhanced | Monthly | 12 months |
| High | Comprehensive | Quarterly | 12 months |
| Medium | Standard | Semiannually | 24 months |
| Low | Streamlined | Annually | 36 months |

All tiers remain subject to event-driven reassessment.

The stricter applicable regulatory, contractual, business resilience, or risk-specific requirement shall govern.

Reassessment intervals shall be calculated from the qualifying assessment completion date.

The initial synthetic inventory does not establish completed assessments or current reassessment deadlines.

## 25. Enhanced Critical Vendor Requirements

Critical third-party relationships shall receive enhanced oversight where applicable, including:

- Detailed business impact evaluation.
- Critical business service dependency mapping.
- Enhanced security due diligence.
- Independent assessment review.
- Business continuity and disaster recovery evaluation.
- Recovery testing evidence review.
- Contingency planning.
- Exit strategy evaluation.
- Fourth-party dependency assessment.
- Concentration risk evaluation.
- Enhanced contractual security review.
- Continuous monitoring.
- Executive governance visibility.

Critical designation does not automatically establish that the vendor presents unacceptable residual risk.

## 26. Classification Override Governance

### VCM-021 - Authorized Overrides

Classification overrides shall follow the TPRM Operating Standard and Delegation of Authority.

| Override Type | Governance Requirement |
|---|---|
| Upward Criticality Override | Documented business impact rationale and authorized review. |
| Downward Criticality Adjustment | Verified change or correction of underlying business dependency information. |
| Mandatory Criticality Designation | Confirmed applicable mandatory criterion and documented review. |
| Removal of Mandatory Designation | Evidence that the mandatory criterion no longer applies and required authorization. |
| Vendor Governance Tier Override | Authorized decision consistent with applicable classification requirements. |

Downward overrides shall not reduce a service below an applicable mandatory classification requirement.

The TPRM Program Lead and required independent reviewers shall evaluate proposed changes in accordance with established delegated authority.

Removal of a Critical designation shall receive applicable ERM concurrence and specialist review.

## 27. Criticality Reassessment Triggers

### VCM-022 - Event-Driven Reevaluation

Criticality shall be reevaluated following material changes, including:

- Expansion of vendor service scope.
- Increased reliance on vendor services.
- New critical business service dependency.
- Changes in business impact tolerances.
- Changes in required recovery objectives.
- Material acquisition or organizational restructuring.
- Changes in vendor substitutability.
- Loss of an alternative service provider.
- Material fourth-party dependency changes.
- Increased infrastructure concentration.
- Significant operational disruption.
- Changes in applicable regulatory requirements.
- Material contractual changes.
- Planned vendor termination.

Reevaluation shall be documented and may result in changes to applicable oversight requirements.

## 28. Roles and Responsibilities

| Role | Responsibility |
|---|---|
| Business Owner | Provides business dependency and impact information. |
| TPRM Analyst | Performs criticality calculations and documents supporting rationale. |
| TPRM Program Lead | Oversees classification consistency and authorized review. |
| Business Continuity Management | Evaluates business impact, resilience, and recovery requirements. |
| Information Security | Provides technology and cybersecurity dependency input. |
| Enterprise Risk Management | Independently challenges material risk and concentration conclusions. |
| Regulatory Compliance | Evaluates applicable regulatory designation requirements. |
| Procurement | Provides supplier alternatives and contractual dependency information. |
| Finance | Evaluates material financial impact. |
| GRC Engineering | Implements approved calculation and validation rules. |
| Internal Audit | Independently evaluates the effectiveness of classification governance. |

Detailed decision authority shall follow the approved RACI matrix and Delegation of Authority.

Internal Audit shall not assume operational classification responsibility.

## 29. Criticality Assessment Data Requirements

### VCM-023 - Minimum Assessment Fields

| Field Name | Data Type | Description |
|---|---|---|
| assessment_id | STRING | Associated risk assessment |
| service_id | STRING | Assessed service relationship |
| business_interruption_score | INTEGER | CF-001 score |
| critical_service_dependency_score | INTEGER | CF-002 score |
| customer_financial_impact_score | INTEGER | CF-003 score |
| vendor_substitutability_score | INTEGER | CF-004 score |
| recovery_time_sensitivity_score | INTEGER | CF-005 score |
| dependency_concentration_score | INTEGER | CF-006 score |
| criticality_score | DECIMAL | Weighted normalized result |
| calculated_criticality_rating | ENUM | Numerical classification |
| mandatory_criterion_results | JSON | Individual criterion outcomes and references |
| governed_criticality_rating | ENUM | Classification after mandatory rules and authorized decisions |
| criticality_rationale | TEXT | Supporting assessment explanation |
| evidence_references | JSON | Supporting business impact evidence |
| assessor_id | STRING | Assessment personnel |
| reviewer_id | STRING | Authorized reviewer where required |
| assessment_date | DATE | Assessment completion date |
| override_decision_id | STRING | Applicable authorized override |
| configuration_version | STRING | Applied calculation rule version |

These fields represent the proposed criticality assessment record.

They shall be incorporated into the application schema during technical development.

## 30. Proposed Criticality Configuration

The following YAML illustrates the proposed configuration rules.

```yaml
criticality_model:
  version: "1.0"
  status: "proposed"

  response_scale:
    minimum: 1
    maximum: 5

  require_all_factors: true

  factor_weights:
    business_interruption: 30
    critical_service_dependency: 25
    customer_financial_impact: 15
    vendor_substitutability: 15
    recovery_time_sensitivity: 10
    dependency_concentration: 5

  recovery_time_scoring:
    - score: 5
      maximum_hours: 4
    - score: 4
      minimum_hours_exclusive: 4
      maximum_hours: 24
    - score: 3
      minimum_hours_exclusive: 24
      maximum_hours: 72
    - score: 2
      minimum_hours_exclusive: 72
      maximum_hours: 168
    - score: 1
      minimum_hours_exclusive: 168

  rating_thresholds_source: "shared_risk_thresholds"

  mandatory_criticality:
    required_criterion_ids:
      - MCC-001
      - MCC-002
      - MCC-003

    allowed_outcomes:
      - applies
      - does_not_apply
      - unknown

    any_applies_rating: critical
    unknown_prevents_finalization: true

  vendor_tier:
    method: highest_rating
    inputs:
      - inherent_risk_rating
      - governed_criticality_rating
    allow_automatic_residual_risk_downgrade: false

  vendor_summary_tier:
    method: highest_in_scope_service_tier

  validation:
    require_complete_responses: true
    require_weights_total: 100
    classify_using_unrounded_score: true
    preserve_calculated_rating: true
    preserve_override_history: true
    require_authorized_override: true
```

This configuration is illustrative.

Executable rules shall be maintained in the controlled risk-scoring-config.yaml deliverable.

Shared thresholds shall not be maintained as conflicting independent configurations.

## 31. Proposed Criticality Calculation Logic

The Python risk scoring engine shall:

1. Validate the service relationship identifier.
2. Confirm all six criticality factors are available.
3. Validate factor scores are integers between 1 and 5.
4. Validate that configured weights total 100%.
5. Normalize each factor score.
6. Calculate weighted factor contributions.
7. Calculate the overall criticality score.
8. Determine the numerical criticality rating.
9. Evaluate mandatory criticality criteria.
10. Identify unresolved mandatory criterion outcomes.
11. Determine the governed criticality rating.
12. Combine governed criticality with inherent risk.
13. Determine the preliminary vendor governance tier.
14. Apply permissible authorized overrides.
15. Determine applicable oversight requirements.
16. Preserve original calculations and configuration references.
17. Generate the assessment result and validation messages.

An incomplete assessment shall not be presented as a finalized classification.

The scoring engine shall not independently authorize vendor activation.

## 32. Criticality Validation Test Scenarios

| Test ID | Scenario | Expected Result |
|---|---|---|
| VCM-TC-001 | All six factor scores equal 1 | Criticality score equals 0 |
| VCM-TC-002 | All six factor scores equal 5 | Criticality score equals 100 |
| VCM-TC-003 | Factor scores equal 5, 5, 4, 4, 5, 3 | Criticality score equals 90 |
| VCM-TC-004 | Factor score equals 0 | Input rejected |
| VCM-TC-005 | Factor score equals 6 | Input rejected |
| VCM-TC-006 | Factor score equals 2.5 | Input rejected |
| VCM-TC-007 | Required factor score is missing | Finalization blocked |
| VCM-TC-008 | Configured weights total 95 | Configuration validation fails |
| VCM-TC-009 | Criticality score equals 34.99 | Low |
| VCM-TC-010 | Criticality score equals 35 | Medium |
| VCM-TC-011 | Criticality score equals 60 | High |
| VCM-TC-012 | Criticality score equals 80 | Critical |
| VCM-TC-013 | Mandatory criterion applies with Low calculated rating | Governed criticality equals Critical |
| VCM-TC-014 | Mandatory criterion outcome is unknown | Finalization blocked |
| VCM-TC-015 | Inherent risk Low and governed criticality Critical | Vendor tier equals Critical |
| VCM-TC-016 | Inherent risk High and governed criticality Medium | Vendor tier equals High |
| VCM-TC-017 | Residual risk decreases to Low | Governance tier remains unchanged absent authorized reclassification |
| VCM-TC-018 | Mandatory Critical designation remains applicable | Downward override below Critical prevented |
| VCM-TC-019 | One vendor has Critical and Medium service tiers | Vendor summary tier equals Critical |
| VCM-TC-020 | Recovery tolerance equals 4 hours | Recovery sensitivity score equals 5 |
| VCM-TC-021 | Recovery tolerance equals 24 hours | Recovery sensitivity score equals 4 |
| VCM-TC-022 | Recovery tolerance equals 72 hours | Recovery sensitivity score equals 3 |
| VCM-TC-023 | Recovery tolerance equals 168 hours | Recovery sensitivity score equals 2 |
| VCM-TC-024 | Recovery tolerance exceeds 168 hours | Recovery sensitivity score equals 1 |
| VCM-TC-025 | Recovery tolerance is negative | Input rejected |
| VCM-TC-026 | Identical valid inputs and configuration version | Identical calculation result |
| VCM-TC-027 | Unauthorized classification override attempted | Authorization denied |
| VCM-TC-028 | Material service dependency increases | Reevaluation required |
| VCM-TC-029 | Calculated tier differs from expected synthetic tier | Discrepancy reported |
| VCM-TC-030 | Criticality assessment is complete but activation gate fails | Vendor activation remains blocked |

These tests are proposed validation requirements.

Execution results shall be recorded during Python implementation.

## 33. Illustrative Vendor Scenarios

| Vendor | Service | Expected Governance Tier | Assessment Focus |
|---|---|---|---|
| Apex Cloud Solutions | Enterprise Cloud Hosting | Critical | Operational dependency and recovery sensitivity |
| Meridian Office Services | Office Supplies | Low | Limited operational dependency |
| Horizon Data Processing | Financial Data Processing | Critical | Business service dependency and customer impact |
| Vertex Payment Systems | Payment Processing | Critical | Critical transaction processing |
| Atlas Network Services | Network Infrastructure | High | Technology and operational dependency |
| Apex Cloud Solutions | Development Sandbox | Medium | Replaceable nonproduction services |

Expected tiers are synthetic scenario labels drawn from the pilot inventory.

They shall not be used to force calculated assessment outcomes.

A High governance tier may arise from High inherent risk even when business criticality is lower.

## 34. Model Calibration and Sensitivity Analysis

### VCM-024 - Validation Requirements

Calibration shall evaluate:

- Weighting reasonableness.
- Consistency of factor scoring.
- Threshold boundary behavior.
- Effects of individual factor changes.
- Effects of mandatory criticality rules.
- Potential overlap between business impact factors.
- Differences between calculated and expected classifications.
- Business service dependency assumptions.
- Recovery time scoring bands.
- Vendor substitution assumptions.
- Concentration risk assumptions.
- Consistency with independent professional judgment.

The proposed 25-relationship pilot dataset shall support model validation.

Discrepancies shall be documented and investigated.

Scores and weights shall not be manipulated solely to obtain the desired pilot distribution.

## 35. Performance Indicators

| Metric ID | Indicator | Proposed Target |
|---|---|---|
| VCM-KPI-001 | Finalized assessments with complete criticality factors | 100% |
| VCM-KPI-002 | Critical relationships with documented business owners | 100% |
| VCM-KPI-003 | Mandatory designations with supporting rationale | 100% |
| VCM-KPI-004 | Material classification overrides with valid authorization | 100% |
| VCM-KPI-005 | Required criticality validation tests passed | 100% before applicable release |
| VCM-KRI-001 | Unauthorized criticality downgrades | Zero |
| VCM-KRI-002 | Finalized classifications with unresolved mandatory criteria | Zero |
| VCM-KRI-003 | Uninvestigated material classification discrepancies | Zero |
| VCM-KRI-004 | Critical relationships without required oversight | Zero |

These indicators represent proposed program targets rather than achieved results.

## 36. Requirements Traceability

| Model Component | Related Requirements |
|---|---|
| Business criticality assessment | STD-005, RAM-024 |
| Mandatory criticality designation | RAM-025 |
| Vendor governance tier | POL-004, STD-007, RAM-026 |
| Classification overrides | STD-008, DOA-020 |
| Vendor monitoring | POL-014, STD-025 |
| Reassessment | POL-015, STD-026 to STD-028 |
| Fourth-party risk | POL-017 |
| Operational resilience | POL-019 |
| Quality assurance | POL-022, STD-037 |
| Controlled automation | POL-024, STD-040, STD-041 |
| Data validation | DD-025 |
| Model configuration | RAM-040 |

Traceability shall be reconciled with the governing requirements catalog before implementation.

## 37. Model Limitations

The proposed criticality model has the following limitations:

- Factor weights reflect organizational judgment.
- Business impact scoring may involve subjective assessments.
- Some assessment factors may contain correlated information.
- Recovery time scoring bands require business validation.
- Vendor substitutability may change over time.
- Enterprise concentration risk cannot be fully represented by a single relationship score.
- Synthetic data does not establish real-world predictive accuracy.
- Regulatory applicability requires separate evaluation.
- Numerical classifications do not replace business impact analysis.

The model supports structured professional judgment rather than replacing it.

## 38. Review and Maintenance

The TPRM Program Lead and Enterprise Risk Management shall coordinate periodic model review.

Reviews shall occur:

- At least annually.
- Following material business service changes.
- Following changes in enterprise risk appetite.
- Following significant operational disruptions.
- Following material classification inconsistencies.
- Following material regulatory changes.
- Following significant audit findings.
- Following changes to the application scoring methodology.

Material changes shall require authorized methodology approval and technical validation.

Historical assessments shall retain their applicable configuration versions.

## 39. Approval and Authorization

| Approval Authority | Status |
|---|---|
| Executive Risk Management Committee | Pending - Simulated |
| Chief Information Security Officer | Pending - Simulated |
| Chief Risk Officer | Pending - Simulated |
| Enterprise Risk Management | Pending - Simulated |
| Business Continuity Management | Pending - Simulated |
| TPRM Program Lead | Draft Prepared |
| GRC Engineering Validation | Pending Implementation |
| Independent Model Validation | Pending |

## 40. Document Revision History

| Version | Author | Description |
|---|---|---|
| 1.0 | Motunrayo Bamiro | Initial enterprise vendor criticality and classification model |

---

## Portfolio Disclaimer

This document is part of an independent professional cybersecurity portfolio developed for Nexora Financial Group, a fictional financial services organization.

All criticality factors, scoring criteria, weights, thresholds, vendor scenarios, mandatory designation rules, and performance targets are proposed and simulated.

The model does not represent an approved corporate business impact methodology, regulatory certification, implemented production application, or independently validated enterprise control.

No confidential employer information, proprietary business impact analyses, actual vendor assessments, or production data are included.

---

**Developed by Motunrayo Bamiro, CISA**

Cybersecurity Governance | Enterprise Risk Management | Third-Party Risk Management | Operational Resilience | GRC Engineering
