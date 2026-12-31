# Enterprise Risk Treatment Methodology

## Nexora Financial Group
### Enterprise Third-Party Risk Management Program

---

## 1. Document Control

| Attribute | Details |
|---|---|
| Document ID | NFG-TPRM-RTM-001 |
| Document Title | Enterprise Risk Treatment Methodology |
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

Nexora Financial Group recognizes that identifying and
assessing third-party risks does not independently
establish effective risk management.

Identified risks must be evaluated, assigned to accountable
owners, and addressed through appropriate risk treatment
strategies.

This methodology establishes a consistent enterprise
approach for determining whether third-party risks should
be mitigated, accepted, avoided, transferred, or addressed
through a combination of treatment strategies.

Risk treatment decisions shall consider residual risk,
business criticality, enterprise risk appetite, regulatory
obligations, mandatory control gates, evidence reliability,
and delegated decision authority.

Automated recommendations shall support professional
judgment but shall not independently authorize risk
acceptance, policy exceptions, or vendor activation.

---

## 3. Purpose

The objectives of this methodology are to:

- Standardize enterprise third-party risk treatment.
- Establish consistent risk treatment decision criteria.
- Align treatment decisions with enterprise risk appetite.
- Assign accountable risk and remediation ownership.
- Establish appropriate remediation requirements.
- Prevent unauthorized risk acceptance.
- Prevent unsupported reductions in residual risk.
- Enforce mandatory governance safeguards.
- Establish treatment monitoring and reassessment.
- Support regulatory and audit traceability.
- Enable controlled GRC workflow automation.
- Support executive risk reporting.

---

## 4. Scope

This methodology applies to identified risks associated
with prospective and existing third-party relationships.

Applicable activities include:

- New vendor onboarding.
- Periodic vendor reassessments.
- Security control assessments.
- SOC report reviews.
- Evidence validation.
- Material service changes.
- Security incidents.
- Business continuity assessments.
- Privacy assessments.
- Financial viability assessments.
- Regulatory compliance assessments.
- Artificial intelligence assessments.
- Fourth-party assessments.
- Concentration risk reviews.
- Contract renewals.
- Vendor termination and transition activities.

---

## 5. Governing Documentation

This methodology operates in conjunction with:

- [TPRM Policy](../02-policies-and-procedures/tprm-policy.md)
- [TPRM Operating Standard](../02-policies-and-procedures/tprm-operating-standard.md)
- [TPRM Operating Procedures](../02-policies-and-procedures/tprm-operating-procedures.md)
- [RACI Matrix](../02-policies-and-procedures/raci-matrix.md)
- [Delegation of Authority](../02-policies-and-procedures/delegation-of-authority.md)
- [Risk Acceptance Standard](../02-policies-and-procedures/risk-acceptance-standard.md)
- [Exception Management Procedure](../02-policies-and-procedures/exception-management-procedure.md)
- [Risk Assessment Methodology](../03-risk-methodology-and-classification/risk-assessment-methodology.md)
- [Vendor Criticality Model](../03-risk-methodology-and-classification/vendor-criticality-model.md)
- [Control Effectiveness Model](../03-risk-methodology-and-classification/control-effectiveness-model.md)
- [Residual Risk Methodology](../03-risk-methodology-and-classification/residual-risk-methodology.md)
- [Risk Scoring Configuration](../03-risk-methodology-and-classification/risk-scoring-config.yaml)
- [Vendor Due Diligence Framework](vendor-due-diligence-framework.md)
- [Evidence Validation Standard](evidence-validation-standard.md)
- [Vendor Evidence Register](vendor-evidence-register.csv)

### Requirement Traceability

| Requirement | Reference |
|---|---|
| Residual risk evaluation | DDR-061 |
| Findings documentation | DDR-062 |
| Remediation action planning | DDR-063 |
| Risk acceptance review | DDR-064 |
| Policy exception review | DDR-065 |
| Independent secondary review | DDR-066 |
| Mandatory enhanced review | DDR-067 |
| Authorized risk treatment decision | DDR-077 |
| Authorized policy exceptions | DDR-078 |
| Separate activation authorization | DDR-084 |

---

## 6. Risk Treatment Governance Principles

### RTM-001: Risk Ownership

Every material third-party risk shall have an identifiable
and accountable enterprise risk owner.

### RTM-002: Evidence-Based Decisions

Treatment decisions shall be supported by documented
assessment results and reliable supporting evidence.

### RTM-003: Risk Appetite Alignment

Treatment decisions shall consider applicable enterprise
risk appetite and tolerance requirements.

### RTM-004: Delegated Authority

Risk acceptance shall be authorized only by personnel
or committees with appropriate delegated authority.

### RTM-005: Segregation of Duties

Risk identification, assessment, remediation validation,
independent review, and risk acceptance shall remain
appropriately separated.

### RTM-006: Mandatory Safeguards

Numerical risk scores shall not override unresolved
mandatory control gates or non-waivable obligations.

### RTM-007: Time-Bound Decisions

Risk acceptance and policy exceptions shall have defined
effective dates, expiration dates, and review conditions.

### RTM-008: Historical Preservation

Original assessment results, findings, decisions, and
remediation deadlines shall remain historically traceable.

### RTM-009: Continuous Oversight

Risk treatment effectiveness shall be monitored throughout
the applicable vendor relationship lifecycle.

### RTM-010: Human Accountability

Automated recommendations shall not independently authorize
risk acceptance, finding closure, policy exceptions,
or vendor activation.

---

## 7. Roles and Responsibilities

| Role | Responsibility |
|---|---|
| TPRM Analyst | Identify risks and recommend treatment strategies |
| TPRM Program Lead | Oversee treatment quality and escalation |
| Business Owner | Own business risk and coordinate corrective actions |
| Information Security | Evaluate cybersecurity risks and compensating controls |
| Enterprise Risk Management | Provide independent risk challenge and methodology oversight |
| Procurement | Coordinate vendor communications and contractual actions |
| Legal | Evaluate legal obligations and contractual risk transfer |
| Regulatory Compliance | Evaluate applicable non-waivable regulatory requirements |
| Privacy | Evaluate privacy risks and applicable obligations |
| Business Continuity Management | Evaluate operational resilience risks |
| Finance | Evaluate financial exposure and applicable transfer mechanisms |
| Remediation Owner | Implement assigned corrective actions |
| Independent Reviewer | Validate assessment and treatment conclusions |
| Delegated Risk Authority | Authorize eligible risk acceptance decisions |
| Executive Risk Management Committee | Review material risk exposures within delegated authority |
| GRC Engineering | Maintain treatment workflow rules and validation logic |
| Internal Audit | Provide independent assurance without operational approval responsibilities |

All responsibilities shall follow the established
RACI Matrix and Delegation of Authority.

---

## 8. Risk Treatment Inputs

Risk treatment decisions shall consider:

- Vendor identifier.
- Service relationship identifier.
- Assessment identifier.
- Inherent risk score and rating.
- Residual risk score and rating.
- Business criticality.
- Governance tier.
- Applicable control deficiencies.
- Evidence confidence and limitations.
- Mandatory control gate outcomes.
- Finding severity.
- Regulatory obligations.
- Contractual requirements.
- Existing compensating controls.
- Enterprise risk appetite.
- Risk concentration.
- Fourth-party dependencies.
- Business justification.
- Treatment feasibility.
- Proposed remediation timelines.
- Independent review requirements.

Missing material information shall remain unresolved
rather than being interpreted as evidence of acceptable risk.

---

## 9. Risk Treatment Strategies

### 9.1 Risk Mitigation

Risk mitigation involves implementing measures intended
to reduce the likelihood or impact of an identified risk.

Examples include:

- Implementing required MFA.
- Restricting privileged access.
- Improving vulnerability remediation.
- Implementing encryption.
- Strengthening network segmentation.
- Improving security monitoring.
- Establishing recovery capabilities.
- Implementing additional contractual security controls.
- Introducing validated compensating controls.

Mitigation shall be supported by measurable corrective
actions and appropriate verification evidence.

### 9.2 Risk Acceptance

Risk acceptance involves an authorized decision to retain
a specified risk for a defined period.

Acceptance shall require:

- Documented risk exposure.
- Business justification.
- Defined scope.
- Appropriate approval authority.
- Applicable independent review.
- Defined acceptance conditions.
- Expiration date.
- Monitoring requirements.
- Reassessment conditions.

Risk acceptance shall not independently close the
underlying control deficiency.

Non-waivable requirements shall not be accepted
as a substitute for compliance.

### 9.3 Risk Avoidance

Risk avoidance involves eliminating or discontinuing
the activity introducing unacceptable risk.

Examples include:

- Rejecting a proposed vendor.
- Discontinuing a high-risk service.
- Removing unnecessary sensitive data access.
- Prohibiting an unsupported technology integration.
- Replacing an unacceptable third-party service.
- Terminating an existing relationship through
  authorized transition procedures.

Avoidance decisions shall consider contractual,
operational, legal, and business continuity implications.

### 9.4 Risk Transfer

Risk transfer involves allocating specified financial
or contractual consequences to another party.

Examples include:

- Cybersecurity insurance.
- Professional liability insurance.
- Contractual indemnification.
- Financial guarantees.
- Appropriate contractual liability provisions.

Risk transfer does not eliminate enterprise accountability.

Insurance exclusions, coverage limits, deductibles,
contractual enforceability, and counterparty reliability
shall be evaluated before reliance.

### 9.5 Combined Treatment

Multiple strategies may be applied to a single risk.

For example, an eligible risk may be temporarily accepted
while remediation is underway, with selected financial
consequences addressed through insurance.

Each treatment component shall have its own documented
conditions and applicable authorization.

---

## 10. Risk Appetite and Tolerance

Risk appetite defines the types and levels of risk the
enterprise is willing to pursue or retain.

Risk tolerance establishes acceptable boundaries
for specific risk exposures or performance measures.

Treatment recommendations shall evaluate the assessed
risk against applicable approved appetite and tolerance
requirements.

### Proposed Appetite Evaluation Outcomes

| Outcome | Interpretation |
|---|---|
| WITHIN_APPETITE | Exposure is within applicable approved boundaries |
| OUTSIDE_APPETITE | Exposure exceeds applicable approved boundaries |
| PENDING_DETERMINATION | Additional information or review is required |
| NON_WAIVABLE | Applicable obligation cannot be overridden |

These outcomes shall be recorded separately from
the residual risk rating.

A Low residual risk rating does not automatically
establish that a risk is within appetite.

A High or Critical governance tier does not independently
establish that residual risk exceeds appetite.

No enterprise-wide numerical appetite threshold is
introduced by this methodology.

Applicable thresholds shall be obtained from authorized
risk appetite documentation and configuration.

---

## 11. Residual Risk Integration

The approved Phase 3 risk scoring methodology shall
remain the governing source for residual risk calculations.

Risk treatment shall not introduce an additional
unapproved risk scoring formula.

### Required Risk Records

| Attribute | Purpose |
|---|---|
| Original inherent risk | Preserve exposure before control mitigation |
| Original residual risk | Preserve historical assessment result |
| Current residual risk | Reflect subsequently validated control conditions |
| Target residual risk | Represent the desired post-treatment exposure |
| Governance tier | Determine required oversight and monitoring |
| Finding severity | Determine remediation and escalation requirements |
| Appetite outcome | Determine alignment with applicable risk boundaries |
| Mandatory gate status | Identify unresolved governance conditions |

Target residual risk represents an expected outcome,
not an achieved risk reduction.

Current residual risk shall be recalculated only when
supported by appropriately validated changes in the
underlying assessment inputs.

Risk acceptance shall not automatically reduce
the calculated residual risk score.

---

## 12. Risk Treatment Decision Workflow

The enterprise risk treatment lifecycle consists of:

1. Identify the risk or control deficiency.
2. Confirm assessment scope and supporting evidence.
3. Determine finding severity where applicable.
4. Review inherent and residual risk exposure.
5. Evaluate business criticality and governance tier.
6. Evaluate mandatory control gates.
7. Determine applicable regulatory and legal obligations.
8. Evaluate risk appetite and tolerance.
9. Identify available treatment strategies.
10. Evaluate treatment feasibility.
11. Recommend appropriate treatment.
12. Assign accountable ownership.
13. Establish remediation or monitoring requirements.
14. Conduct applicable independent review.
15. Obtain required authorization.
16. Implement the authorized treatment.
17. Validate treatment effectiveness.
18. Reassess residual risk where appropriate.
19. Reevaluate applicable mandatory gates.
20. Preserve the decision and supporting audit trail.

```mermaid
flowchart TD
    A[Identified Third-Party Risk] --> B[Validate Assessment and Evidence]
    B --> C[Evaluate Mandatory Gates]
    C --> D{Non-Waivable Failure?}
    D -->|Yes| E[Remediate or Avoid]
    D -->|No| F[Evaluate Residual Risk and Appetite]
    F --> G[Recommend Treatment Strategy]
    G --> H[Mitigate]
    G --> I[Accept if Eligible]
    G --> J[Avoid]
    G --> K[Transfer]
    H --> L[Authorized Treatment Review]
    I --> L
    J --> L
    K --> L
    E --> L
    L --> M[Implement and Monitor]
    M --> N[Validate Effectiveness]
    N --> O[Reassess Risk and Gates]
    O --> P[Separate Activation Decision]
```

---

## 13. Risk Treatment Decision Matrix

| Condition | Recommended Action | Governance Requirement |
|---|---|---|
| Non-waivable requirement failure | Mitigate or avoid | No waiver or acceptance as a substitute for compliance |
| Unresolved mandatory gate failure | Remediate or hold; evaluate permitted exception eligibility if applicable | No unsupported activation |
| Unknown mandatory gate status | Obtain evidence and complete review | Maintain unresolved status |
| Critical residual risk | Enhanced mitigation or avoidance evaluation | Executive escalation and independent review |
| High residual risk | Prioritized mitigation or eligible acceptance evaluation | Executive risk authority and independent review |
| Medium residual risk | Risk-proportionate mitigation or eligible acceptance | Authorized business management review |
| Low residual risk | Monitor, mitigate, or formally retain where required | Delegated business risk authority |
| Insufficient evidence | Obtain and validate additional evidence | Prevent unsupported mitigation credit |
| Material appetite breach | Escalate and develop treatment plan | Applicable authorized risk decision |
| Expired acceptance | Reassess and escalate | No automatic renewal |
| Verified treatment implementation | Reassess applicable controls | Authorized validation required |

These recommendations do not constitute
automated risk authorization.

Where conditions overlap, the most restrictive
applicable governance requirement shall prevail.

---

## 14. Mandatory Control Gate Evaluation

All twelve enterprise mandatory control gates
shall remain subject to applicable validation.

| Gate | Governance Requirement |
|---|---|
| MCG-001 | Accountable business owner |
| MCG-002 | Required risk assessment |
| MCG-003 | Authorized sensitive information access |
| MCG-004 | Required privileged access MFA |
| MCG-005 | Restricted information protection |
| MCG-006 | Applicable incident notification obligations |
| MCG-007 | Material regulatory compliance |
| MCG-008 | Resolution or required treatment of critical findings |
| MCG-009 | Required critical-service resilience |
| MCG-010 | Authorized risk treatment decision |
| MCG-011 | Authorized policy exceptions |
| MCG-012 | Required contractual approval |

The precise gate requirements and eligibility rules
shall follow the established operating standard.

### Gate Safeguards

- Missing gate records shall remain unresolved.
- Failed gates shall not be treated as satisfied.
- Pending gates shall not be treated as satisfied.
- Non-applicability requires documented validation.
- Permitted exceptions require appropriate authorization.
- Unverified exception claims shall not remove blocking conditions.
- Non-waivable requirements shall not be overridden.
- Satisfying all gates shall not independently authorize activation.

Risk acceptance and policy exception authorization
shall remain separate governance activities.

---

## 15. Finding Severity and Treatment Priority

Finding severity shall reflect the underlying
control deficiency and associated risk exposure.

Severity considerations include:

- Potential business impact.
- Likelihood of adverse consequences.
- Sensitivity of affected information.
- Privileged access exposure.
- Regulatory implications.
- Financial reporting implications.
- Operational resilience impact.
- Control importance.
- Duration of exposure.
- Existing compensating controls.
- Evidence reliability.
- Systemic or recurring deficiencies.

Finding severity shall not automatically equal
the vendor governance tier or overall residual risk rating.

A Medium residual risk relationship may contain
a Critical finding requiring immediate escalation.

---

## 16. Remediation and Escalation Targets

The established enterprise remediation targets apply.

| Finding Severity | Remediation Target | Escalation Deadline |
|---|---|---|
| Critical | 15 Calendar Days | Immediately, no later than 24 hours |
| High | 30 Calendar Days | Within 2 Business Days |
| Medium | 90 Calendar Days | Within 5 Business Days |
| Low | 180 Calendar Days | Within 10 Business Days |

### Deadline Requirements

- Remediation deadlines begin from finding issuance.
- Escalation deadlines begin from finding identification.
- Calendar-day remediation targets shall remain distinct
  from business-day escalation targets.
- Business-day calculations shall use the approved
  enterprise business calendar.
- Original deadlines shall be preserved.
- Extensions require appropriate authorization.
- Extensions shall not erase historical overdue status.
- An extension shall not independently authorize
  continued exposure or vendor activation.

---

## 17. Risk Mitigation Plans

A mitigation plan shall include:

- Treatment identifier.
- Associated risk or finding identifier.
- Vendor and service identifiers.
- Assessment identifier.
- Description of the deficiency.
- Root cause where established.
- Proposed corrective action.
- Accountable remediation owner.
- Supporting stakeholders.
- Original remediation deadline.
- Current authorized deadline.
- Target residual risk where applicable.
- Required verification evidence.
- Interim compensating controls.
- Implementation dependencies.
- Escalation requirements.
- Treatment status.
- Independent validation requirements.

Mitigation plans shall be sufficiently specific
to support objective completion verification.

A statement such as "improve security controls"
shall not constitute an adequate remediation plan.

---

## 18. Compensating Control Assessment

A compensating control may reduce exposure where
the primary control is deficient or unavailable.

The proposed compensating control shall be evaluated for:

- Relationship to the original control objective.
- Applicable risk coverage.
- Design suitability.
- Implementation status.
- Operating effectiveness.
- Evidence confidence.
- Scope limitations.
- Sustainability.
- Monitoring requirements.
- Additional risks introduced.
- Applicable contractual and regulatory constraints.

Compensating controls shall not automatically be
considered equivalent to required primary controls.

Where a specific requirement is non-waivable,
compensating controls do not independently permit
noncompliance.

The reviewer shall document the rationale for
any associated mitigation credit.

---

## 19. Risk Acceptance Eligibility

Risk acceptance may be considered only when:

- The risk is sufficiently understood and documented.
- The accountable business risk owner is identified.
- Applicable mandatory requirements have been evaluated.
- Non-waivable obligations are not being overridden.
- The acceptance scope is clearly defined.
- Business justification is documented.
- Treatment alternatives have been considered.
- Required independent reviews are completed.
- Appropriate decision authority is identified.
- Monitoring and expiration conditions are defined.
- Residual exposure is transparently communicated.

Risk acceptance shall not be used solely to:

- Avoid remediation deadlines.
- Bypass assessment requirements.
- Conceal material control deficiencies.
- Override mandatory governance safeguards.
- Eliminate overdue findings from reporting.
- Avoid independent review.
- Authorize a prohibited activity.

---

## 20. Risk Acceptance Authority and Duration

The established Delegation of Authority and
Risk Acceptance Standard shall govern authorization.

| Residual Risk Rating | Maximum Acceptance Period | Approval Authority |
|---|---:|---|
| Critical | 30 Calendar Days | Executive Risk Management Committee or higher delegated authority |
| High | 90 Calendar Days | Designated Executive Risk Owner |
| Medium | 180 Calendar Days | Authorized Business Management |
| Low | 365 Calendar Days | Delegated Business Risk Owner |

High-risk acceptances require applicable independent
Enterprise Risk Management and Information Security review.

Critical-risk acceptances require enhanced review and
the applicable executive governance process.

More restrictive obligations, finding-level authority,
or mandatory gate requirements shall take precedence.

The maximum acceptance period is a ceiling rather
than an automatic entitlement.

Approval periods shall not be calculated from the
date of the initial request unless that date is also
the authorized effective date.

---

## 21. Risk Acceptance Decision Record

Each acceptance decision shall document:

- Unique risk acceptance identifier.
- Associated finding or risk identifier.
- Vendor identifier.
- Service identifier.
- Assessment identifier.
- Residual risk score and rating.
- Risk description.
- Business justification.
- Treatment alternatives considered.
- Acceptance eligibility determination.
- Applicable legal and regulatory review.
- Compensating controls.
- Independent review results.
- Accountable risk owner.
- Authorized approver.
- Approval authority.
- Decision date.
- Effective date.
- Expiration date.
- Monitoring requirements.
- Reassessment triggers.
- Decision status.
- Supporting evidence references.

An acceptance request shall not be represented
as an approved acceptance.

---

## 22. Risk Acceptance Lifecycle

| Status | Description |
|---|---|
| DRAFT | Acceptance request is being prepared |
| SUBMITTED | Request submitted for consideration |
| UNDER_REVIEW | Applicable reviews are in progress |
| PENDING_APPROVAL | Awaiting authorized decision |
| APPROVED | Authorized decision has been recorded |
| REJECTED | Request was not approved |
| EXPIRED | Authorized acceptance period has ended |
| REVOKED | Acceptance withdrawn by authorized authority |
| SUPERSEDED | Replaced by a subsequent authorized decision |

An approved acceptance shall be evaluated against
its effective date, expiration date, scope, and conditions
before being treated as currently valid.

### Expiration Monitoring

Proposed advance notifications shall occur:

- 30 calendar days before expiration.
- 15 calendar days before expiration.
- 7 calendar days before expiration.
- On the expiration date.
- Following expiration while unresolved.

Where an acceptance duration is shorter than a
notification interval, only applicable notification
dates shall be scheduled.

Risk acceptances shall not renew automatically.

Renewal requires a new assessment of current exposure
and a new authorized decision.

---

## 23. Policy Exceptions

A policy exception represents authorized deviation
from a specified internal policy or standard requirement,
where such deviation is permitted.

A risk acceptance represents an authorized decision
to retain a specified risk.

The two records shall not be treated as interchangeable.

### Required Exception Considerations

- Specific policy or standard requirement.
- Reason for the proposed deviation.
- Applicability of the requirement.
- Eligibility for an exception.
- Associated risks.
- Compensating controls.
- Defined scope.
- Effective date and expiration date.
- Appropriate approval authority.
- Monitoring requirements.
- Exit or remediation plan.

Where both risk acceptance and a policy exception
are required, both decisions shall be documented
and appropriately authorized.

---

## 24. Risk Avoidance and Vendor Rejection

Risk avoidance shall be evaluated when:

- A non-waivable requirement cannot be satisfied.
- Residual risk cannot be adequately treated.
- Material security deficiencies remain unresolved.
- Required assurance cannot be established.
- The vendor cannot meet applicable business requirements.
- Contractual or regulatory restrictions prohibit the service.
- An acceptable alternative is available.

### Existing Relationship Considerations

For active vendors, avoidance decisions shall consider:

- Operational dependency.
- Business continuity.
- Contractual termination rights.
- Data migration and return.
- Access removal.
- Service transition requirements.
- Customer impact.
- Regulatory obligations.
- Concentration and replacement risk.

An existing vendor relationship shall not be
automatically terminated by a scoring engine.

Authorized business, legal, and operational
decisions remain necessary.

---

## 25. Risk Transfer Evaluation

Proposed transfer arrangements shall be evaluated for:

- Scope of transferred consequences.
- Contractual enforceability.
- Coverage limits.
- Coverage exclusions.
- Applicable deductibles.
- Counterparty financial reliability.
- Policy expiration.
- Claims conditions.
- Uncovered operational exposure.
- Uncovered regulatory obligations.
- Remaining enterprise accountability.

The financial impact potentially transferred
shall be recorded separately from security
control effectiveness.

Insurance or indemnification shall not automatically
increase technical control effectiveness scores.

---

## 26. Treatment Status Model

| Status | Description |
|---|---|
| IDENTIFIED | Risk has been identified |
| UNDER_EVALUATION | Treatment options are being evaluated |
| TREATMENT_PROPOSED | A treatment recommendation exists |
| PENDING_REVIEW | Required review remains outstanding |
| PENDING_AUTHORIZATION | Awaiting an authorized decision |
| AUTHORIZED | Treatment decision has been authorized |
| IN_PROGRESS | Treatment implementation is underway |
| PENDING_VALIDATION | Completion claimed but not yet validated |
| EFFECTIVE | Authorized validation supports treatment effectiveness |
| INEFFECTIVE | Treatment failed to achieve its objective |
| REASSESSMENT_REQUIRED | Updated risk assessment is required |
| CANCELLED | Treatment withdrawn through authorized action |
| CLOSED | Required completion and closure criteria satisfied |

Treatment status shall remain separate from:

- Finding status.
- Remediation action status.
- Risk acceptance status.
- Policy exception status.
- Assessment status.
- Vendor relationship status.
- Activation authorization.

An authorized treatment plan does not establish
that implementation is complete.

---

## 27. Treatment Validation and Closure

Treatment effectiveness shall be evaluated using
appropriate evidence and authorized review.

### Validation Requirements

1. Confirm the original risk or finding.
2. Confirm the authorized treatment objective.
3. Review completed corrective actions.
4. Validate supporting evidence.
5. Confirm affected systems and populations.
6. Evaluate remaining deficiencies.
7. Evaluate compensating control effectiveness.
8. Reassess applicable risk exposure.
9. Reevaluate mandatory gate implications.
10. Obtain required independent review.
11. Document the validation conclusion.
12. Record authorized closure where applicable.

Risk acceptance alone shall not close a
control deficiency as remediated.

Finding closure shall follow the applicable
findings management and remediation procedures.

---

## 28. Residual Risk Reassessment

Residual risk reassessment shall be considered when:

- Corrective actions are independently validated.
- Material control conditions change.
- New supporting evidence becomes available.
- Compensating controls are implemented or removed.
- Material vendor incidents occur.
- Applicable risk acceptances expire.
- Policy exceptions expire.
- Service scope materially changes.
- Significant fourth-party dependencies change.
- Applicable risk obligations change.

Reassessment shall utilize the governing
risk scoring configuration.

Historical risk scores shall remain preserved.

Updated assessment results shall be associated
with a new assessment event or version.

Changes to the residual risk score shall include
documented rationale and supporting evidence.

---

## 29. Secondary Review Requirements

The established secondary review coverage applies.

| Governance Tier | Minimum Secondary Review Coverage |
|---|---:|
| Critical | 100% |
| High | 100% |
| Medium | 20% |
| Low | 10% |

Mandatory enhanced review triggers shall take
precedence over sampling percentages.

Required reviews shall evaluate:

- Risk identification and assessment quality.
- Treatment recommendation suitability.
- Finding severity.
- Evidence sufficiency.
- Acceptance eligibility.
- Delegated authority.
- Mandatory gate implications.
- Compensating control suitability.
- Remediation deadlines.
- Treatment effectiveness.

Reviewers shall not independently approve
their own assessment work.

---

## 30. Risk Treatment Data Model

The following proposed fields shall support
structured treatment records.

| Field | Description |
|---|---|
| treatment_id | Unique treatment record identifier |
| vendor_id | Associated vendor identifier |
| service_id | Associated service relationship |
| assessment_id | Associated assessment |
| finding_id | Associated finding where applicable |
| risk_description | Description of the identified risk |
| inherent_risk_score | Historical inherent risk score |
| residual_risk_score | Applicable residual risk score |
| residual_risk_rating | Applicable residual risk rating |
| governance_tier | Service governance classification |
| finding_severity | Applicable finding severity |
| appetite_outcome | Risk appetite determination |
| mandatory_gate_reference | Associated gate where applicable |
| treatment_strategy | Selected treatment approach |
| treatment_rationale | Basis for recommendation |
| risk_owner_id | Accountable risk owner |
| treatment_owner_id | Responsible treatment owner |
| proposed_date | Treatment proposal date |
| authorization_status | Current authorization status |
| authorized_by | Applicable decision authority |
| authorization_date | Authorized decision date |
| original_due_date | Original treatment deadline |
| current_due_date | Current authorized deadline |
| target_residual_risk | Desired post-treatment exposure |
| treatment_status | Current treatment lifecycle status |
| evidence_reference | Supporting evidence reference |
| validation_status | Treatment validation result |
| validated_by | Authorized validation reviewer |
| validation_date | Validation completion date |
| closure_date | Authorized closure date |
| related_acceptance_id | Related risk acceptance |
| related_exception_id | Related policy exception |

Multiple treatment actions may be associated
with a single finding or risk.

Independent risks shall remain distinguishable
even where they share a common treatment plan.

---

## 31. Record Identifiers and Relationships

| Record Type | Identifier Prefix |
|---|---|
| Vendor | VND |
| Service Relationship | SVC |
| Assessment | ASM |
| Evidence | EVD |
| Finding | FND |
| Risk Treatment | TRT |
| Remediation Action | REM |
| Risk Acceptance | RA |
| Policy Exception | EXC |
| Quality Assurance Review | QA |

### Proposed Data Relationships

- One vendor may provide multiple services.
- One service may have multiple assessments.
- One assessment may contain multiple findings.
- One finding may require multiple treatment actions.
- One treatment may require multiple remediation actions.
- A treatment may reference an applicable risk acceptance.
- A treatment may reference an applicable policy exception.
- Multiple evidence records may support a treatment.
- Treatment validation shall remain historically traceable.

All relationships shall be validated against
the applicable source records.

---

## 32. GRC Engineering Requirements

| Requirement ID | Functional Requirement |
|---|---|
| RTM-FR-001 | Generate unique treatment identifiers |
| RTM-FR-002 | Associate treatment with vendor and service records |
| RTM-FR-003 | Associate treatment with applicable assessments |
| RTM-FR-004 | Associate treatment with identified findings |
| RTM-FR-005 | Evaluate mandatory control gate conditions |
| RTM-FR-006 | Capture applicable appetite determinations |
| RTM-FR-007 | Recommend risk treatment strategies |
| RTM-FR-008 | Identify non-waivable requirement conflicts |
| RTM-FR-009 | Evaluate risk acceptance eligibility |
| RTM-FR-010 | Determine required approval authority |
| RTM-FR-011 | Validate maximum acceptance duration |
| RTM-FR-012 | Calculate remediation deadlines |
| RTM-FR-013 | Calculate applicable escalation deadlines |
| RTM-FR-014 | Identify overdue remediation activities |
| RTM-FR-015 | Preserve original remediation deadlines |
| RTM-FR-016 | Identify expired acceptance decisions |
| RTM-FR-017 | Generate acceptance expiration notifications |
| RTM-FR-018 | Validate treatment status transitions |
| RTM-FR-019 | Capture compensating control references |
| RTM-FR-020 | Identify reassessment requirements |
| RTM-FR-021 | Preserve historical risk assessment results |
| RTM-FR-022 | Enforce applicable independent review |
| RTM-FR-023 | Prevent unauthorized risk acceptance |
| RTM-FR-024 | Prevent automatic finding closure |
| RTM-FR-025 | Prevent automatic activation authorization |
| RTM-FR-026 | Generate treatment oversight reports |

These requirements represent proposed target
application capabilities.

Implementation and test coverage shall be
documented separately.

---

## 33. Proposed Automated Decision Logic

The future risk treatment module shall evaluate
structured records using controlled business rules.

### Decision Logic Specification

```text
INPUT:
    Assessment record
    Finding record
    Mandatory gate outcomes
    Evidence validation status
    Risk appetite determination
    Delegated authority configuration

VALIDATE:
    Required identifiers
    Required assessment fields
    Record relationships
    Permitted status values
    Applicable approval requirements

IF required information is missing:
    Recommend additional review
    Do not authorize activation

IF non-waivable requirement has failed:
    Recommend remediation or avoidance
    Mark acceptance as ineligible

ELSE IF mandatory gates remain unresolved:
    Maintain blocking conditions
    Recommend remediation or authorized eligibility review

ELSE:
    Evaluate residual risk and risk appetite
    Recommend applicable treatment options

IF risk acceptance is requested:
    Determine required approval authority
    Validate eligibility
    Validate proposed acceptance duration
    Require applicable independent review

IF acceptance is expired:
    Flag reassessment and escalation

IF remediation completion is claimed:
    Require supporting evidence and authorized validation

OUTPUT:
    Treatment recommendations
    Required approval authority
    Applicable deadlines
    Unresolved governance conditions
    Reassessment requirements

PROHIBITED OUTPUT:
    Automated risk acceptance
    Automated policy exception approval
    Automated finding closure
    Automated vendor activation authorization
```

The module shall distinguish between an automated
recommendation and an authorized decision record.

---

## 34. Proposed Quality Assurance Test Scenarios

| Test ID | Scenario | Expected Outcome |
|---|---|---|
| RTM-TC-001 | Non-waivable requirement failure | Acceptance marked ineligible |
| RTM-TC-002 | Failed mandatory control gate | Blocking condition preserved |
| RTM-TC-003 | Missing mandatory gate record | Gate remains unresolved |
| RTM-TC-004 | Low residual risk with mandatory gate failure | No automatic activation |
| RTM-TC-005 | Critical residual risk | Executive escalation recommended |
| RTM-TC-006 | High risk acceptance requested by unauthorized approver | Authorization rejected |
| RTM-TC-007 | Critical acceptance requested for 31 days | Duration validation fails |
| RTM-TC-008 | High acceptance requested for 91 days | Duration validation fails |
| RTM-TC-009 | Medium acceptance requested for 181 days | Duration validation fails |
| RTM-TC-010 | Low acceptance requested for 366 days | Duration validation fails |
| RTM-TC-011 | Acceptance reaches expiration | Reassessment and escalation flagged |
| RTM-TC-012 | Risk acceptance approved | Residual risk score unchanged |
| RTM-TC-013 | Remediation completion claimed without evidence | Closure remains unverified |
| RTM-TC-014 | Remediation deadline extended | Original deadline preserved |
| RTM-TC-015 | Critical finding identified | Immediate escalation required |
| RTM-TC-016 | Reviewer attempts self-approval | Independent review remains unsatisfied |
| RTM-TC-017 | Insurance coverage provided | No automatic security control score increase |
| RTM-TC-018 | Policy exception recorded without risk decision | Separate risk decision requirement preserved |
| RTM-TC-019 | Treatment target entered | Current residual risk unchanged |
| RTM-TC-020 | All mandatory gates satisfied | Separate activation decision still required |
| RTM-TC-021 | Unknown appetite determination | Additional review required |
| RTM-TC-022 | Historical assessment reassessed | Original assessment results preserved |
| RTM-TC-023 | Acceptance approved but not yet effective | Acceptance not treated as currently valid |
| RTM-TC-024 | Acceptance revoked before expiration | Acceptance no longer valid |
| RTM-TC-025 | Treatment references nonexistent finding | Record validation fails |

These scenarios are proposed acceptance tests.

They have not yet been executed against the
Phase 4 risk treatment module.

---

## 35. Illustrative Risk Treatment Scenario

### Apex Cloud Solutions

This scenario extends the existing fictional
Phase 3 pilot assessment.

### Historical Assessment Baseline

| Attribute | Result |
|---|---|
| Service | Enterprise Cloud Hosting |
| Service ID | SVC-000001 |
| Governance Tier | Critical |
| Inherent Risk Score | 80.70 |
| Residual Risk Score | 43.63 |
| Relevant Control | CTRL-004 |
| Mandatory Gate | MCG-004 |
| Control Concern | Required privileged access MFA not implemented |
| Activation Authorized | No |

### Proposed Treatment Evaluation

| Attribute | Recommendation |
|---|---|
| Primary Treatment | Mitigate |
| Alternative Treatment | Avoid if mandatory requirements cannot be satisfied |
| Proposed Remediation | Implement required privileged access MFA |
| Accountable Risk Owner | Assigned Business Owner |
| Responsible Remediation Owner | Vendor Security Management |
| Technical Reviewer | Information Security |
| Mandatory Gate Outcome | Unresolved failure |
| Independent Review | Required |
| Activation Recommendation | Maintain hold |

### Proposed Remediation Activities

1. Identify the applicable privileged account population.
2. Implement required MFA enforcement.
3. Review applicable service and system configurations.
4. Document any privileged authentication exceptions.
5. Obtain supporting configuration evidence.
6. Validate required MFA coverage.
7. Assess operating effectiveness where applicable.
8. Complete independent secondary review.
9. Reevaluate CTRL-004 effectiveness.
10. Recalculate residual risk using validated inputs.
11. Reevaluate MCG-004.
12. Route outstanding risks for authorized decisions.

### Treatment Conclusion

The historical residual risk score of 43.63 does not
remove the unresolved mandatory control failure.

Risk acceptance shall not be used as an unsupported
substitute for the required gate determination.

Any permitted exception requires separate eligibility
review and authorized approval.

No reduction in residual risk shall be recorded
until supported by validated assessment inputs.

This treatment plan is illustrative.

No actual remediation, acceptance, or vendor
activation has been authorized.

---

## 36. Phase 3 Pilot Integration

Phase 4 shall evaluate historical assessment
conditions without overwriting Phase 3 results.

| Historical Condition | Count | Proposed Treatment Activity |
|---|---:|---|
| Unimplemented controls | 37 | Evaluate findings and corrective actions |
| Unverified controls | 31 | Obtain and validate supporting evidence |
| Unassessed controls | 12 | Complete applicable assessments |
| Proposed non-applicable controls | 77 | Complete applicability determinations |
| Vendor classification discrepancies | 6 | Review and reconcile classifications |
| Pending mandatory gates | 299 | Obtain evidence and complete governance reviews |
| Failed mandatory gates | 1 | Evaluate remediation and blocking conditions |

These categories may overlap and shall not be
summed as a count of unique findings.

Not every historical control condition shall
automatically become a formal risk finding.

Finding creation shall follow the applicable
severity, materiality, and evidence requirements.

---

## 37. Risk Treatment Performance Indicators

| Metric | Proposed Target |
|---|---:|
| Material identified risks assigned to owners | 100% |
| Critical findings escalated within required timeframe | 100% |
| Required risk decisions appropriately authorized | 100% |
| Required independent reviews completed | 100% |
| Approved acceptances with expiration dates | 100% |
| Expired acceptances without required escalation | 0 |
| Unauthorized risk acceptance decisions | 0 |
| Unsupported finding closures | 0 |
| Unauthorized vendor activations | 0 |

### Additional Oversight Metrics

- Open risks by severity.
- Open findings by governance tier.
- Risks outside appetite.
- Treatment strategies by category.
- Remediation actions overdue.
- Average remediation completion time.
- Active risk acceptances.
- Upcoming acceptance expirations.
- Expired risk acceptances.
- Active policy exceptions.
- Unresolved mandatory gate failures.
- Risks awaiting authorized decisions.
- Reopened findings.
- Validated residual risk reductions.

All metrics shall include documented denominators,
reporting periods, and relevant data quality limitations.

Proposed targets shall not be represented as
achieved operational performance.

---

## 38. Records Retention and Auditability

Risk treatment records shall preserve:

- Original assessment results.
- Identified risks and deficiencies.
- Supporting evidence.
- Treatment recommendations.
- Treatment alternatives considered.
- Independent review decisions.
- Authorized risk decisions.
- Original and revised remediation deadlines.
- Approval and expiration dates.
- Treatment implementation records.
- Validation conclusions.
- Subsequent reassessment results.
- Historical status changes.

Records shall be maintained according to
applicable retention and access requirements.

Only synthetic records shall be published
within this public portfolio.

---

## 39. Professional Alignment

The methodology is designed to support concepts
commonly associated with:

- NIST Cybersecurity Framework 2.0.
- NIST SP 800-30 Risk Assessment.
- NIST SP 800-39 Information Security Risk Management.
- NIST SP 800-161 Cybersecurity Supply Chain Risk Management.
- ISO 31000 Risk Management.
- ISO/IEC 27005 Information Security Risk Management.
- ISO/IEC 27001 Information Security Management Systems.
- Applicable third-party risk management guidance.

This conceptual alignment does not represent
a completed control-by-control framework mapping,
regulatory certification, or independent compliance opinion.

---

## 40. Review and Maintenance

This methodology shall be reviewed:

- At least annually.
- Following material enterprise risk appetite changes.
- Following changes to delegated authority.
- Following significant vendor security incidents.
- Following significant regulatory changes.
- Following material scoring methodology changes.
- Following material risk treatment failures.
- Following significant quality assurance findings.

Changes shall require documented review,
version control, applicable authorization,
and stakeholder communication.

Material changes to automated decision logic
shall require regression testing before use.

---

## 41. Approval Record

| Role | Approval Responsibility | Status |
|---|---|---|
| TPRM Program Lead | Methodology development | Proposed |
| Information Security | Technical risk review | Pending |
| Enterprise Risk Management | Methodology and appetite review | Pending |
| Business Management | Risk ownership review | Pending |
| Legal and Regulatory Compliance | Applicable obligations review | Pending |
| Executive Risk Management Committee | Governance approval | Pending |

No actual corporate approval has been granted.

---

## 42. Document Revision History

| Version | Date | Description | Author |
|---|---|---|---|
| 1.0 | December 31, 2026 | Initial Enterprise Risk Treatment Methodology | Motunrayo Bamiro |

---

## Disclaimer

This methodology forms part of an independent professional
cybersecurity governance, risk management, compliance,
and GRC engineering portfolio.

Nexora Financial Group and all associated vendor relationships,
assessments, risk treatment activities, and governance
decisions are fictional.

No actual confidential vendor documentation, proprietary
employer information, production credentials, or customer
information is included.

This methodology does not constitute regulatory certification,
actual enterprise risk authorization, or production readiness.

---

**Developed by Motunrayo Bamiro, CISA**

Cybersecurity Governance | Enterprise Risk Management |
Third-Party Risk Management | Security Assurance |
GRC Engineering
