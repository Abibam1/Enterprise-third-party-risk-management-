# Enterprise Findings Management Procedure

## Nexora Financial Group
### Enterprise Third-Party Risk Management Program

---

## 1. Document Control

| Attribute | Details |
|---|---|
| Document ID | NFG-TPRM-FMP-001 |
| Document Title | Enterprise Findings Management Procedure |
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

Nexora Financial Group recognizes that effective
third-party risk management requires more than
identifying control deficiencies.

Identified deficiencies must be evaluated, documented,
assigned to accountable owners, remediated, independently
validated where required, and formally closed.

This procedure establishes a standardized enterprise
approach to findings management throughout the
third-party relationship lifecycle.

All material findings shall remain traceable to
supporting assessments, control requirements,
evidence records, remediation actions, and
authorized governance decisions.

Automated workflows shall support findings management
without independently authorizing risk acceptance,
policy exceptions, finding closure, or vendor activation.

---

## 3. Purpose

The objectives of this procedure are to:

- Standardize enterprise findings management.
- Establish consistent finding identification criteria.
- Define finding severity classifications.
- Assign accountable risk and remediation owners.
- Establish remediation and escalation deadlines.
- Track corrective action implementation.
- Prevent unsupported finding closures.
- Preserve original remediation deadlines.
- Identify recurring and systemic control deficiencies.
- Support risk acceptance and exception management.
- Maintain defensible audit trails.
- Support executive risk reporting.
- Enable controlled GRC workflow automation.

---

## 4. Scope

This procedure applies to findings identified during:

- New vendor onboarding.
- Vendor security due diligence.
- Inherent risk assessments.
- Control effectiveness assessments.
- Residual risk assessments.
- SOC 1 and SOC 2 report reviews.
- Evidence validation.
- Periodic vendor reassessments.
- Event-driven assessments.
- Security incident reviews.
- Business continuity assessments.
- Privacy assessments.
- Regulatory compliance assessments.
- Fourth-party risk assessments.
- Artificial intelligence assessments.
- Continuous monitoring activities.
- Remediation verification.
- Vendor termination and transition activities.

Findings may relate to vendor-operated controls,
Nexora-operated controls, or shared responsibilities.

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
- [Evidence Validation Standard](evidence-validation-standard.md)
- [Vendor Evidence Register](vendor-evidence-register.csv)
- [SOC Report Review Procedure](soc-report-review-procedure.md)
- [Risk Treatment Methodology](risk-treatment-methodology.md)

### Requirement Traceability

| Requirement | Reference |
|---|---|
| Findings management | POL-009 |
| Control effectiveness evaluation | DDR-060 |
| Residual risk evaluation | DDR-061 |
| Findings documentation | DDR-062 |
| Remediation action planning | DDR-063 |
| Risk acceptance review | DDR-064 |
| Policy exception review | DDR-065 |
| Independent secondary review | DDR-066 |
| Mandatory enhanced review | DDR-067 |
| Findings management procedure | SOP-009 |

---

## 6. Findings Management Principles

### FMP-001: Accountability

Every issued finding shall have an identifiable
accountable enterprise risk owner.

### FMP-002: Evidence-Based Identification

Findings shall be supported by documented assessment
results, observations, or other relevant evidence.

### FMP-003: Risk-Proportionate Severity

Finding severity shall reflect the nature of the
deficiency and its associated risk exposure.

### FMP-004: Timely Escalation

Material findings shall be escalated within the
established enterprise escalation requirements.

### FMP-005: Remediation Accountability

Corrective actions shall have identifiable owners,
defined objectives, and applicable deadlines.

### FMP-006: Independent Validation

Required validation shall be performed by
appropriately authorized reviewers.

Individuals shall not independently approve
their own corrective action implementation.

### FMP-007: Historical Preservation

Original findings, severity decisions, deadlines,
and supporting evidence shall remain traceable.

### FMP-008: Mandatory Governance Safeguards

Finding closure shall not independently authorize
vendor activation or override mandatory control gates.

### FMP-009: Transparent Risk Reporting

Accepted, overdue, deferred, and recurring findings
shall remain visible in applicable risk reporting.

### FMP-010: Human Accountability

Automated recommendations shall not independently
authorize finding closure or risk acceptance.

---

## 7. Roles and Responsibilities

| Role | Responsibility |
|---|---|
| TPRM Analyst | Identify, document, and evaluate potential findings |
| TPRM Program Lead | Oversee findings quality, prioritization, and escalation |
| Business Owner | Own associated business risk |
| Vendor Control Owner | Implement assigned vendor corrective actions |
| Internal Control Owner | Implement assigned Nexora corrective actions |
| Information Security | Evaluate technical security deficiencies |
| Enterprise Risk Management | Provide independent challenge and methodology oversight |
| Privacy | Evaluate privacy-related findings |
| Regulatory Compliance | Evaluate compliance implications |
| Legal | Evaluate legal and contractual obligations |
| Procurement | Coordinate vendor communications |
| Business Continuity Management | Evaluate resilience-related deficiencies |
| Independent Reviewer | Perform required secondary review and validation |
| Delegated Risk Authority | Authorize eligible risk acceptance |
| Executive Risk Management Committee | Review material risks within delegated authority |
| GRC Engineering | Maintain findings workflow and validation logic |
| Internal Audit | Provide independent assurance without operational approval responsibilities |

Decision rights shall follow the established
RACI Matrix and Delegation of Authority.

---

## 8. Finding Sources

Potential findings may originate from:

| Source | Illustrative Finding |
|---|---|
| Vendor security questionnaire | Required security control not implemented |
| SOC report review | Material access management exception |
| Evidence validation | Required assurance cannot be established |
| Control assessment | Inadequate encryption configuration |
| Continuous monitoring | Material deterioration in vendor security posture |
| Security incident | Unresolved incident response deficiency |
| Business continuity review | Recovery capabilities not demonstrated |
| Privacy assessment | Inadequate personal information protection |
| Contract review | Required security obligation absent |
| Fourth-party assessment | Material downstream assurance gap |
| AI assessment | Unauthorized use of restricted information |
| Regulatory compliance review | Applicable obligation not satisfied |
| Internal audit | Identified third-party governance deficiency |

A potential finding shall be evaluated before
being represented as a confirmed control failure.

---

## 9. Finding Classification

### 9.1 Confirmed Control Deficiency

Evidence establishes that an applicable control
is absent, inadequately designed, or ineffective.

### 9.2 Assurance Deficiency

Available evidence is insufficient to support
the required assurance conclusion.

An assurance deficiency does not necessarily
establish that the control is unimplemented.

### 9.3 Assessment Gap

A required assessment activity remains incomplete.

### 9.4 Applicability Gap

A proposed control exclusion has not been
appropriately evaluated or authorized.

### 9.5 Governance Deficiency

A required ownership, approval, review,
or governance activity is missing.

### 9.6 Contractual Deficiency

An applicable contractual requirement is missing,
inadequate, or not demonstrated.

### 9.7 Compliance Deficiency

An applicable legal or regulatory obligation
has not been satisfied or adequately demonstrated.

### 9.8 Recurring or Systemic Deficiency

A previously identified deficiency has recurred,
or multiple observations indicate a broader
control environment weakness.

---

## 10. Finding Identification Procedure

### FMP-P001: Identify Potential Finding

The analyst shall:

1. Identify the relevant vendor and service.
2. Identify the associated assessment.
3. Identify the applicable control requirement.
4. Review the observed deficiency.
5. Evaluate available supporting evidence.
6. Determine whether the control is applicable.
7. Distinguish confirmed failure from uncertainty.
8. Evaluate potential business impact.
9. Record the identification timestamp.
10. Create a proposed finding record.

Critical concerns shall be escalated immediately,
without waiting for formal finding issuance.

### FMP-P002: Validate Potential Finding

The reviewer shall evaluate:

- Assessment scope.
- Control applicability.
- Supporting evidence.
- Existing control conditions.
- Relevant risk exposure.
- Potential duplication.
- Existing compensating controls.
- Applicable mandatory governance gates.
- Whether additional clarification is required.

Potential findings shall not be automatically
converted into confirmed deficiencies.

---

## 11. Finding Documentation Requirements

Each issued finding shall include:

- Unique finding identifier.
- Vendor identifier.
- Service relationship identifier.
- Assessment identifier.
- Control identifier.
- Applicable requirement reference.
- Finding title.
- Finding classification.
- Condition observed.
- Expected control requirement.
- Associated risk exposure.
- Potential business impact.
- Supporting evidence references.
- Finding severity.
- Accountable risk owner.
- Responsible remediation owner.
- Identification timestamp.
- Issuance date.
- Original remediation deadline.
- Applicable escalation deadline.
- Recommended treatment.
- Mandatory gate references where applicable.
- Current finding status.

Root cause shall be documented when established.

An unknown root cause shall not be fabricated.

---

## 12. Finding Statement Structure

Finding descriptions shall follow a consistent
risk-based documentation approach.

### Criteria

The applicable policy, control, contractual,
or regulatory requirement.

### Condition

The observed control deficiency or assurance limitation.

### Cause

The established reason for the deficiency,
where known.

### Consequence

The potential adverse effect of the deficiency.

### Recommendation

The proposed corrective action or next step.

### Illustrative Finding Statement

Criteria:

Required privileged accounts must use
multi-factor authentication.

Condition:

The synthetic assessment identifies required
privileged access MFA as not implemented.

Cause:

Pending root cause investigation.

Consequence:

Unauthorized privileged access could result
in system compromise or unauthorized changes.

Recommendation:

Implement required MFA enforcement and provide
evidence covering the applicable privileged
account population.

---

## 13. Finding Severity Classification

Finding severity shall be determined independently
of the vendor's overall governance tier.

| Severity | General Description |
|---|---|
| Critical | Severe exposure requiring immediate attention and executive escalation |
| High | Material exposure requiring prioritized remediation |
| Medium | Meaningful exposure requiring documented corrective action |
| Low | Limited exposure requiring proportionate remediation or monitoring |

### Critical Severity Indicators

- Severe exposure affecting critical services.
- Material failure of a required security safeguard.
- Significant exposure of restricted information.
- Severe operational resilience deficiency.
- Material non-waivable compliance failure.
- Serious risk of unauthorized privileged access.

### High Severity Indicators

- Material control implementation deficiencies.
- Significant weaknesses affecting sensitive systems.
- Inadequate incident detection or response capabilities.
- Material independent assurance limitations.
- Significant recurring control deficiencies.

### Medium Severity Indicators

- Control weaknesses with meaningful but limited exposure.
- Partial implementation of applicable controls.
- Documentation deficiencies affecting control assurance.
- Operational inconsistencies requiring corrective action.

### Low Severity Indicators

- Limited administrative or procedural deficiencies.
- Minor control improvement opportunities that qualify as findings.
- Limited documentation inconsistencies without material exposure.

These indicators guide professional judgment.

No finding shall receive a severity rating solely
because a particular indicator is present.

Mandatory gate failures require separate
governance evaluation regardless of severity.

---

## 14. Severity Evaluation Factors

Reviewers shall consider:

- Potential business impact.
- Likelihood of adverse consequences.
- Information sensitivity.
- Privileged access exposure.
- Service criticality.
- Regulatory implications.
- Financial reporting implications.
- Operational dependency.
- Existing compensating controls.
- Duration of exposure.
- Extent of affected systems.
- Evidence reliability.
- Control recurrence.
- Concentration risk.
- Potential downstream consequences.

The reviewer shall document the severity rationale.

A numerical severity calculation shall not be
introduced without appropriate methodology approval.

---

## 15. Finding Severity and Vendor Risk

The following concepts shall remain distinct:

| Concept | Purpose |
|---|---|
| Inherent Risk | Exposure before considering controls |
| Residual Risk | Remaining exposure after evaluated control mitigation |
| Governance Tier | Required assessment and oversight intensity |
| Finding Severity | Priority and impact of an individual deficiency |
| Mandatory Gate Status | Satisfaction of applicable governance prerequisites |

A vendor with Medium residual risk may contain
a Critical finding.

A Critical vendor may contain a Low severity finding.

The overall residual risk score shall not automatically
reduce the severity of an individual deficiency.

---

## 16. Formal Finding Issuance

### FMP-P003: Issue Finding

Following applicable review:

1. Confirm the finding classification.
2. Confirm the associated assessment scope.
3. Confirm the severity determination.
4. Assign the accountable risk owner.
5. Identify the responsible remediation owner.
6. Establish the issuance date.
7. Calculate the original remediation deadline.
8. Document the escalation requirement.
9. Communicate the finding to applicable stakeholders.
10. Record the finding in the centralized register.
11. Establish required follow-up activities.

A dispute regarding the finding shall be recorded
and evaluated through the appropriate governance process.

A dispute shall not automatically remove
mandatory blocking conditions or reset deadlines.

---

## 17. Remediation and Escalation Requirements

The established enterprise remediation and
escalation requirements shall apply.

| Severity | Remediation Target | Escalation Deadline |
|---|---|---|
| Critical | 15 Calendar Days | Immediately, no later than 24 hours |
| High | 30 Calendar Days | Within 2 Business Days |
| Medium | 90 Calendar Days | Within 5 Business Days |
| Low | 180 Calendar Days | Within 10 Business Days |

### Deadline Calculation Rules

Remediation deadlines begin from finding issuance.

Escalation deadlines begin from finding identification.

Critical escalation uses elapsed hours.

Other escalation deadlines use the approved
enterprise business calendar.

Where the business calendar is unavailable,
the calculated deadline shall be marked preliminary.

The original remediation deadline shall remain
historically preserved.

More stringent applicable obligations
shall take precedence.

---

## 18. Finding Ownership and Assignment

Each issued finding shall identify:

### Accountable Risk Owner

The enterprise representative responsible for
the business risk associated with the finding.

### Responsible Remediation Owner

The individual or function responsible for
implementing corrective actions.

### Assessment Reviewer

The individual responsible for evaluating
the finding and supporting evidence.

### Validation Reviewer

The authorized individual responsible for
evaluating remediation completion.

### Secondary Reviewer

The independent reviewer assigned where
enhanced or sampled review is required.

Vendor remediation responsibility shall not
eliminate Nexora's accountability for its
third-party risk exposure.

---

## 19. Finding Lifecycle Status Model

| Status | Description |
|---|---|
| IDENTIFIED | Potential finding has been recorded |
| UNDER_REVIEW | Classification and evidence are being evaluated |
| OPEN | Finding has been formally issued |
| REMEDIATION_PLANNED | Corrective action plan has been documented |
| IN_REMEDIATION | Corrective action implementation is underway |
| PENDING_VALIDATION | Corrective action completion has been claimed |
| VALIDATION_FAILED | Supporting evidence does not establish completion |
| CLOSED | Required remediation and closure criteria have been satisfied |
| REOPENED | Previously closed finding requires renewed investigation |
| DISMISSED | Authorized review determines the proposed finding is unsupported |
| SUPERSEDED | Finding has been replaced through a documented governance decision |

Risk acceptance, policy exception, and overdue
status shall be maintained as separate attributes.

A finding shall not be marked CLOSED solely
because its associated risk has been accepted.

---

## 20. Permitted Status Transitions

| Current Status | Permitted Next Status |
|---|---|
| IDENTIFIED | UNDER_REVIEW |
| UNDER_REVIEW | OPEN, DISMISSED |
| OPEN | REMEDIATION_PLANNED, IN_REMEDIATION, SUPERSEDED |
| REMEDIATION_PLANNED | IN_REMEDIATION, SUPERSEDED |
| IN_REMEDIATION | PENDING_VALIDATION |
| PENDING_VALIDATION | CLOSED, VALIDATION_FAILED |
| VALIDATION_FAILED | IN_REMEDIATION |
| CLOSED | REOPENED |
| REOPENED | UNDER_REVIEW |
| DISMISSED | UNDER_REVIEW through authorized reconsideration |
| SUPERSEDED | No routine transition |

All transitions shall require applicable
authorization and supporting rationale.

Superseded findings shall reference their
replacement records.

Reopening shall preserve the original finding,
closure history, deadlines, and supporting evidence.

Any additional remediation period shall require
a documented authorized decision.

---

## 21. Findings Management Workflow

```mermaid
flowchart TD
    A[Potential Finding Identified] --> B[Evidence and Applicability Review]
    B --> C{Finding Substantiated?}
    C -->|No| D[Authorized Dismissal]
    C -->|Yes| E[Classify Severity]
    E --> F[Assign Owners and Issue Finding]
    F --> G[Calculate Deadlines and Escalate]
    G --> H[Develop Remediation Plan]
    H --> I[Implement Corrective Actions]
    I --> J[Submit Completion Evidence]
    J --> K[Authorized Validation]
    K --> L{Validation Successful?}
    L -->|No| I
    L -->|Yes| M[Required Secondary Review]
    M --> N[Authorized Finding Closure]
    N --> O[Reassess Residual Risk and Gates]
    O --> P[Continuous Monitoring]
    P -->|Recurrence Identified| Q[Reopen or Create Linked Finding]
    Q --> B
```

Risk acceptance and policy exception workflows
may operate alongside remediation.

They do not independently authorize
remediated finding closure.

---

## 22. Remediation Action Planning

### FMP-P004: Establish Corrective Action Plan

Each remediation action shall include:

- Unique remediation action identifier.
- Associated finding identifier.
- Corrective action description.
- Accountable remediation owner.
- Expected implementation outcome.
- Required completion evidence.
- Original action deadline.
- Current authorized deadline.
- Implementation dependencies.
- Interim compensating controls.
- Applicable milestones.
- Current remediation status.

One finding may require multiple corrective actions.

Action deadlines shall not extend beyond the
applicable finding deadline without appropriate
documented authorization.

All required corrective actions shall be evaluated
before the parent finding is eligible for closure.

---

## 23. Remediation Monitoring

### FMP-P005: Monitor Corrective Actions

TPRM Operations shall monitor:

- Assigned remediation ownership.
- Corrective action progress.
- Upcoming remediation deadlines.
- Missed milestones.
- Outstanding supporting evidence.
- Unresolved implementation dependencies.
- Compensating control effectiveness.
- Changes in risk exposure.
- Applicable mandatory gate conditions.
- Required escalation activities.

### Proposed Monitoring Cadence

| Finding Severity | Minimum Progress Review |
|---|---|
| Critical | Weekly or more frequently when warranted |
| High | Weekly |
| Medium | Monthly |
| Low | Monthly |

Critical findings may require daily follow-up
depending on the nature of the exposure.

This cadence supplements rather than replaces
the established vendor monitoring requirements.

---

## 24. Deadline Notifications

The following proposed notification schedule
shall support remediation monitoring.

- 30 calendar days before the deadline.
- 15 calendar days before the deadline.
- 7 calendar days before the deadline.
- On the deadline.
- Following the deadline while unresolved.

Notifications falling before finding issuance
shall not be generated retroactively.

Urgent or Critical findings shall receive
additional risk-proportionate communication.

Automated notifications shall not replace
required initial escalation.

---

## 25. Overdue Finding Management

An issued finding shall be classified as
currently overdue when:

- Its current authorized remediation deadline
  has passed; and
- Required closure criteria remain unsatisfied; and
- It has not been validly superseded.

Risk acceptance shall not automatically
remove an overdue classification.

### Proposed Overdue Indicators

| Indicator | Definition |
|---|---|
| Current Overdue | Current authorized deadline has passed |
| Original Deadline Breach | Finding was unresolved when the original deadline passed |
| Days Overdue | Calendar days beyond the current deadline while unresolved |
| Overdue at Closure | Days beyond the applicable deadline when closed |
| Extension Count | Number of authorized deadline extensions |

Historical deadline breaches shall remain
visible after an extension or finding closure.

---

## 26. Remediation Deadline Extensions

### FMP-P006: Evaluate Extension Request

An extension request shall include:

- Associated finding identifier.
- Original remediation deadline.
- Current authorized deadline.
- Requested revised deadline.
- Business justification.
- Reason for delay.
- Remaining risk exposure.
- Implementation progress.
- Interim compensating controls.
- Proposed completion milestones.
- Applicable approval authority.
- Required monitoring conditions.

An extension shall require approval under
the established delegation requirements.

Pending extension requests shall not change
the current authorized deadline.

Approved extensions shall preserve:

- Original deadlines.
- Previous authorized deadlines.
- Historical overdue status.
- Approval details.
- Decision rationale.

An extension shall not independently authorize
risk acceptance, policy exceptions, or activation.

---

## 27. Risk Acceptance and Finding Management

Eligible findings may be associated with
authorized risk acceptance decisions.

The finding record shall retain:

- Associated risk acceptance identifier.
- Decision status.
- Acceptance scope.
- Effective date.
- Expiration date.
- Applicable conditions.
- Monitoring requirements.

Risk acceptance does not:

- Establish remediation completion.
- Increase control effectiveness automatically.
- Reduce residual risk automatically.
- Remove overdue remediation history.
- Override non-waivable requirements.
- Authorize vendor activation independently.

Expired or revoked acceptances shall trigger
appropriate review and escalation.

Risk acceptance shall follow the governing
Risk Acceptance Standard.

---

## 28. Policy Exception Integration

Where a finding involves an eligible deviation
from an internal policy requirement, an authorized
policy exception may be required.

The finding shall reference the corresponding
exception record where applicable.

Risk acceptance and policy exception approval
shall remain separate decisions.

A policy exception shall not be treated as
evidence that the underlying control is effective.

Non-waivable requirements shall not be overridden.

---

## 29. Remediation Evidence Submission

### FMP-P007: Request Completion Evidence

The remediation owner shall provide evidence
demonstrating the implemented corrective action.

Supporting evidence may include:

- Configuration exports.
- Access management records.
- System-generated reports.
- Updated approved procedures.
- Security testing results.
- Incident response test records.
- Recovery testing results.
- Independent assurance documentation.
- Relevant approval records.
- Operational execution evidence.

Management statements without sufficient
supporting evidence shall not independently
establish finding closure eligibility.

All evidence shall follow the established
Evidence Validation Standard.

---

## 30. Remediation Validation

### FMP-P008: Validate Corrective Action

The authorized reviewer shall:

1. Confirm the original finding requirements.
2. Review the corrective action objective.
3. Review implementation evidence.
4. Confirm evidence authenticity and relevance.
5. Evaluate applicable control population coverage.
6. Evaluate implementation completeness.
7. Evaluate operating effectiveness where required.
8. Identify remaining control limitations.
9. Evaluate compensating controls.
10. Determine residual risk implications.
11. Reevaluate applicable mandatory gates.
12. Document the validation conclusion.
13. Obtain required secondary review.

### Validation Outcomes

| Outcome | Description |
|---|---|
| NOT_STARTED | Validation has not commenced |
| PENDING | Supporting evidence remains under review |
| PASSED | Required corrective action has been substantiated |
| PARTIAL | Corrective action addresses only part of the deficiency |
| FAILED | Evidence does not establish successful remediation |

A partial or failed validation shall not
authorize finding closure.

---

## 31. Finding Closure Requirements

### FMP-P009: Authorize Finding Closure

A finding may be closed as remediated only when:

- The finding is associated with valid source records.
- All required corrective actions are complete.
- Required supporting evidence has been evaluated.
- Remediation validation has passed.
- Applicable secondary review has been completed.
- Remaining limitations have been appropriately evaluated.
- An authorized closure decision has been recorded.

### Required Closure Attributes

- Finding identifier.
- Final validation outcome.
- Supporting evidence references.
- Authorized validation reviewer.
- Validation completion date.
- Required secondary review reference.
- Authorized closure decision.
- Closure approver.
- Closure timestamp.
- Closure rationale.
- Reassessment requirements.
- Mandatory gate implications.

Closure shall not independently authorize
vendor activation.

An authorized scope change eliminating the
original exposure shall require documented
reassessment and appropriate disposition.

---

## 32. Finding Reopening and Recurrence

### FMP-P010: Reevaluate Closed Finding

A previously closed finding may require
reopening when:

- Closure evidence is subsequently invalidated.
- Corrective actions were not sustained.
- The original deficiency remains unresolved.
- Material new information contradicts the
  original closure conclusion.
- Required control effectiveness deteriorates.

A newly recurring deficiency after successful
historical remediation may instead be recorded
as a new linked finding.

The reviewer shall document whether reopening
or creating a recurring finding is appropriate.

Historical records shall not be overwritten.

---

## 33. Duplicate and Systemic Findings

Potential duplicate findings shall be evaluated
using:

- Vendor and service relationship.
- Control requirement.
- Nature of the deficiency.
- Affected environment.
- Assessment scope.
- Identification period.
- Existing unresolved findings.

Separate service exposures shall not be
merged merely because they share a vendor
or control identifier.

Where multiple findings have a shared root cause,
a common remediation initiative may be established.

Each affected relationship shall retain
its own risk and assessment traceability.

---

## 34. Mandatory Control Gate Integration

Findings shall inform applicable mandatory
control gate determinations.

| Gate | Potential Finding Relationship |
|---|---|
| MCG-001 | Missing accountable business ownership |
| MCG-002 | Required assessment not completed |
| MCG-003 | Unauthorized sensitive information access |
| MCG-004 | Required privileged access MFA missing |
| MCG-005 | Restricted information protection deficiency |
| MCG-006 | Applicable incident notification deficiency |
| MCG-007 | Material regulatory noncompliance |
| MCG-008 | Unresolved Critical finding |
| MCG-009 | Required critical-service resilience deficiency |
| MCG-010 | Missing authorized risk decision |
| MCG-011 | Unauthorized policy exception |
| MCG-012 | Incomplete required contractual approval |

Gate determinations shall follow the precise
requirements in the governing operating standard.

A closed finding shall not automatically mark
every associated mandatory gate as satisfied.

The applicable gate shall be independently
reevaluated using current supporting evidence.

---

## 35. Residual Risk Reassessment

Validated remediation may support updates to
the applicable control assessment inputs.

The governing Phase 3 risk scoring engine
shall be used for residual risk recalculation.

The following shall remain historically preserved:

- Original inherent risk score.
- Original residual risk score.
- Original control assessment.
- Original evidence confidence.
- Finding identification and issuance details.
- Remediation and validation history.

Updated risk scores shall be associated
with a subsequent assessment event or version.

A finding status change alone shall not
produce an unsupported numerical risk reduction.

---

## 36. Secondary Review Requirements

The established enterprise secondary
review requirements shall apply.

| Governance Tier | Minimum Review Coverage |
|---|---|
| Critical | 100% |
| High | 100% |
| Medium | 20% |
| Low | 10% |

These percentages apply to the applicable
assessment population.

Mandatory enhanced review requirements
shall take precedence.

The secondary reviewer shall evaluate:

- Finding classification.
- Evidence sufficiency.
- Severity rationale.
- Ownership assignment.
- Remediation deadlines.
- Mandatory gate implications.
- Risk treatment recommendations.
- Remediation validation.
- Closure eligibility.

Reviewers shall not independently approve
their own assessment or remediation work.

---

## 37. Findings Register Data Model

| Field | Description |
|---|---|
| finding_id | Unique finding identifier |
| vendor_id | Associated vendor identifier |
| service_id | Associated service relationship |
| assessment_id | Associated assessment |
| control_id | Applicable control identifier |
| requirement_id | Applicable requirement reference |
| risk_domain | Relevant enterprise risk domain |
| finding_source | Source of the finding |
| finding_title | Concise finding description |
| finding_type | Finding classification |
| criteria | Expected control requirement |
| condition | Observed deficiency |
| root_cause | Established cause where available |
| risk_impact | Potential adverse consequences |
| severity | Finding severity |
| severity_rationale | Basis for severity determination |
| governance_tier | Service governance classification |
| historical_residual_score | Original assessment risk score |
| evidence_id | Primary supporting evidence reference |
| mandatory_gate_id | Associated mandatory gate |
| risk_owner_id | Accountable business risk owner |
| remediation_owner_id | Responsible remediation owner |
| identified_at | Finding identification timestamp |
| issued_date | Formal finding issuance date |
| escalation_due_at | Applicable escalation deadline |
| escalated_at | Actual escalation timestamp |
| original_due_date | Original remediation deadline |
| current_due_date | Current authorized remediation deadline |
| extension_count | Number of authorized extensions |
| finding_status | Current lifecycle status |
| treatment_strategy | Proposed or selected risk treatment |
| validation_status | Remediation validation outcome |
| validation_evidence_id | Supporting remediation evidence |
| validated_by | Authorized validation reviewer |
| validated_at | Validation timestamp |
| secondary_review_id | Applicable independent review reference |
| risk_acceptance_id | Associated risk acceptance record |
| exception_id | Associated policy exception |
| original_deadline_breached | Historical deadline breach indicator |
| closed_by | Authorized closure approver |
| closed_at | Authorized closure timestamp |
| closure_rationale | Basis for finding closure |
| related_finding_id | Recurring or related finding |
| superseded_by_finding_id | Replacement finding reference |
| last_updated_at | Most recent record update |
| record_version | Current record version |

The fields represent a proposed logical data model.

Additional relationship tables may be required
for multiple evidence records, controls,
mandatory gates, or related findings.

---

## 38. Record Relationships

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

### Relationship Requirements

- One vendor may provide multiple services.
- One service may have multiple assessments.
- One assessment may contain multiple findings.
- One finding may reference multiple evidence records.
- One finding may require multiple remediation actions.
- One finding may require multiple treatment decisions.
- One finding may have historical acceptance decisions.
- Findings may reference related or recurring findings.
- Historical validation and closure records shall be preserved.

All applicable identifiers shall be reconciled
against their governing source records.

---

## 39. GRC Engineering Requirements

| Requirement ID | Functional Requirement |
|---|---|
| FMP-FR-001 | Generate unique finding identifiers |
| FMP-FR-002 | Validate vendor and service relationships |
| FMP-FR-003 | Validate assessment identifiers |
| FMP-FR-004 | Validate enterprise control references |
| FMP-FR-005 | Associate supporting evidence records |
| FMP-FR-006 | Record finding classification |
| FMP-FR-007 | Record finding severity and rationale |
| FMP-FR-008 | Calculate remediation deadlines |
| FMP-FR-009 | Calculate applicable escalation deadlines |
| FMP-FR-010 | Identify missing finding ownership |
| FMP-FR-011 | Validate finding lifecycle transitions |
| FMP-FR-012 | Associate remediation actions |
| FMP-FR-013 | Identify overdue findings |
| FMP-FR-014 | Preserve original remediation deadlines |
| FMP-FR-015 | Maintain authorized extension history |
| FMP-FR-016 | Associate risk acceptance records |
| FMP-FR-017 | Associate policy exception records |
| FMP-FR-018 | Capture remediation validation outcomes |
| FMP-FR-019 | Prevent closure without required evidence |
| FMP-FR-020 | Enforce applicable secondary review |
| FMP-FR-021 | Prevent unauthorized finding closure |
| FMP-FR-022 | Preserve finding reopening history |
| FMP-FR-023 | Identify recurring findings |
| FMP-FR-024 | Identify potential duplicate findings |
| FMP-FR-025 | Flag associated mandatory gate concerns |
| FMP-FR-026 | Identify reassessment requirements |
| FMP-FR-027 | Generate findings oversight reports |
| FMP-FR-028 | Prevent automatic vendor activation |

These requirements represent proposed application
capabilities.

Implementation and test coverage shall be
documented separately.

---

## 40. Proposed Automated Decision Logic

```text
INPUT:
    Finding record
    Assessment record
    Evidence references
    Remediation action records
    Risk acceptance records
    Policy exception records
    Approval and validation records

VALIDATE:
    Required identifiers
    Record relationships
    Finding classification
    Severity values
    Required ownership
    Permitted lifecycle statuses

IF potential finding is unconfirmed:
    Route for analyst and reviewer evaluation

IF issued finding has missing required ownership:
    Flag governance deficiency

IF finding severity is Critical:
    Flag immediate escalation requirement

IF current deadline has passed
AND finding remains unresolved:
    Flag current overdue status

IF deadline extension is requested:
    Require applicable authorization
    Preserve original deadline

IF risk acceptance is approved:
    Record acceptance relationship
    Preserve unresolved finding status

IF remediation completion is claimed:
    Require supporting evidence
    Route for authorized validation

IF validation is partial or failed:
    Prevent finding closure
    Return finding for corrective action

IF validation has passed:
    Check required corrective actions
    Check applicable secondary review
    Check closure authority
    Mark eligible for human closure decision

IF authorized closure decision is recorded:
    Validate the decision record
    Preserve the complete audit history
    Flag applicable reassessment requirements

OUTPUT:
    Finding validation results
    Remediation deadlines
    Escalation requirements
    Overdue indicators
    Missing governance requirements
    Closure eligibility
    Reassessment recommendations

PROHIBITED:
    Automatic risk acceptance
    Automatic policy exception approval
    Automatic finding closure
    Automatic vendor activation
```

---

## 41. Proposed Quality Assurance Test Scenarios

| Test ID | Scenario | Expected Outcome |
|---|---|---|
| FMP-TC-001 | Duplicate finding identifier | Validation fails |
| FMP-TC-002 | Invalid service identifier | Record validation fails |
| FMP-TC-003 | Unverified control assertion | No automatic confirmed finding |
| FMP-TC-004 | Proposed non-applicable control | Applicability review required |
| FMP-TC-005 | Issued finding without risk owner | Governance deficiency flagged |
| FMP-TC-006 | Critical finding issued | 15-day remediation target calculated |
| FMP-TC-007 | High finding issued | 30-day remediation target calculated |
| FMP-TC-008 | Medium finding issued | 90-day remediation target calculated |
| FMP-TC-009 | Low finding issued | 180-day remediation target calculated |
| FMP-TC-010 | Critical concern identified | Immediate escalation required |
| FMP-TC-011 | Finding deadline passes | Overdue status flagged |
| FMP-TC-012 | Extension request remains pending | Current deadline unchanged |
| FMP-TC-013 | Authorized extension recorded | Original deadline preserved |
| FMP-TC-014 | Risk acceptance approved | Finding not automatically closed |
| FMP-TC-015 | Policy exception approved | Finding not automatically remediated |
| FMP-TC-016 | Vendor claims remediation without evidence | Closure prevented |
| FMP-TC-017 | Remediation validation fails | Closure prevented |
| FMP-TC-018 | Required corrective action incomplete | Closure prevented |
| FMP-TC-019 | Required secondary review missing | Closure prevented |
| FMP-TC-020 | Unauthorized closure attempt | Authorization validation fails |
| FMP-TC-021 | Reviewer attempts self-approval | Independent review remains unsatisfied |
| FMP-TC-022 | All closure prerequisites satisfied | Eligible for human closure decision |
| FMP-TC-023 | Closed finding subsequently reopened | Historical closure preserved |
| FMP-TC-024 | Finding linked to nonexistent evidence | Reference validation fails |
| FMP-TC-025 | Extension approved after original deadline breach | Historical breach retained |
| FMP-TC-026 | Validated finding closure | Reassessment flagged |
| FMP-TC-027 | Finding closed with unresolved mandatory gate | Gate remains unresolved |
| FMP-TC-028 | All findings closed | No automatic vendor activation |

These are proposed acceptance tests.

They have not yet been executed against
the Phase 4 findings management module.

---

## 42. Illustrative Findings Management Scenario

### Apex Cloud Solutions

This fictional scenario extends the existing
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

### Illustrative Proposed Finding

| Attribute | Proposed Value |
|---|---|
| Finding Title | Required privileged access MFA not implemented |
| Finding Type | Confirmed Control Deficiency within simulated assessment |
| Proposed Severity | Critical, subject to authorized review |
| Treatment Strategy | Mitigate |
| Risk Owner | Assigned Business Owner |
| Remediation Owner | Vendor Security Management |
| Validation Reviewer | Information Security |
| Mandatory Gate | MCG-004 |
| Initial Finding Status | UNDER_REVIEW |

### Hypothetical Deadline Calculation

If authorized issuance occurs on December 31, 2026:

- Remediation target: 15 calendar days.
- Original remediation deadline: January 15, 2027.

The escalation deadline shall be calculated
from the actual identification timestamp.

No historical identification or escalation
timestamp is fabricated.

### Proposed Corrective Actions

1. Identify the applicable privileged account population.
2. Implement required MFA enforcement.
3. Obtain supporting authentication configurations.
4. Validate privileged account coverage.
5. Review applicable authentication exceptions.
6. Evaluate operating effectiveness.
7. Complete required independent review.
8. Obtain authorized finding closure.
9. Recalculate applicable residual risk.
10. Reevaluate MCG-004.

### Illustrative Governance Conclusion

The overall residual risk score does not
remove the individual control deficiency.

The applicable mandatory gate remains
unresolved until appropriately reevaluated.

This scenario does not establish actual
remediation, closure, or corporate approval.

---

## 43. Phase 3 Pilot Integration

The original Phase 3 pilot assessment results
shall remain the historical baseline.

| Historical Assessment Condition | Count | Proposed Findings Activity |
|---|---:|---|
| Unimplemented controls | 37 | Evaluate potential control deficiencies |
| Unverified controls | 31 | Evaluate potential assurance deficiencies |
| Unassessed controls | 12 | Evaluate assessment gaps |
| Proposed non-applicable controls | 77 | Complete applicability reviews |
| Vendor classification discrepancies | 6 | Evaluate governance discrepancies |
| Pending mandatory gates | 299 | Evaluate unresolved governance conditions |
| Failed mandatory gates | 1 | Evaluate blocking condition and treatment |

These categories may overlap.

They shall not be summed as a count
of unique enterprise findings.

Each candidate finding shall be evaluated for:

- Applicability.
- Evidence sufficiency.
- Materiality.
- Duplication.
- Associated control requirements.
- Required governance action.

The vendor findings register shall preserve
the distinction between proposed findings
and formally issued findings.

---

## 44. Findings Management Performance Indicators

| Metric | Proposed Target |
|---|---:|
| Issued findings assigned to accountable owners | 100% |
| Critical findings escalated within deadline | 100% |
| Required remediation validation completed | 100% |
| Required independent reviews completed | 100% |
| Findings closed within applicable deadline | At least 95% |
| Unsupported finding closures | 0 |
| Unauthorized finding closures | 0 |
| Unauthorized vendor activations | 0 |

These are proposed performance targets,
not achieved operational results.

### Additional Reporting Indicators

- Open findings by severity.
- Open findings by vendor governance tier.
- Open findings by risk domain.
- Currently overdue findings.
- Original deadline breaches.
- Average finding age.
- Average remediation completion time.
- Findings awaiting evidence.
- Findings awaiting validation.
- Findings associated with risk acceptance.
- Findings associated with policy exceptions.
- Recurring findings.
- Reopened findings.
- Findings with authorized extensions.
- Unresolved mandatory gate failures.

---

## 45. Metric Calculation Requirements

### Current Overdue Finding Rate

Open overdue findings divided by eligible
open issued findings, multiplied by 100.

### On-Time Closure Rate

Findings closed on or before their applicable
authorized deadline divided by findings
closed during the reporting period,
multiplied by 100.

Original-deadline performance shall also
be reported separately.

### Average Finding Age

Average elapsed calendar days since issuance
for unresolved issued findings.

### Critical Escalation Compliance

Critical findings escalated within the required
deadline divided by Critical findings whose
escalation deadline has elapsed or whose
escalation has already occurred within
the measured population, multiplied by 100.

Missing escalation records shall not be
silently excluded from the applicable denominator.

Metrics with no eligible denominator
shall be reported as not applicable.

All metrics shall include the reporting period,
population definition, and relevant limitations.

---

## 46. Records Retention and Auditability

Findings management records shall preserve:

- Original assessment observations.
- Supporting evidence.
- Finding classification decisions.
- Severity determination and changes.
- Ownership assignments.
- Original and revised deadlines.
- Escalation history.
- Corrective action plans.
- Remediation progress.
- Extension decisions.
- Risk acceptance decisions.
- Policy exception decisions.
- Validation outcomes.
- Authorized closure decisions.
- Reopening history.
- Related assessment events.

Records shall be protected and retained
according to applicable enterprise requirements.

Only synthetic records shall be included
in the public portfolio repository.

---

## 47. Review and Maintenance

This procedure shall be reviewed:

- At least annually.
- Following material methodology changes.
- Following significant vendor incidents.
- Following material remediation failures.
- Following regulatory or contractual changes.
- Following significant quality assurance findings.
- Following changes to delegated authority.
- Following changes to automated workflow logic.

Material changes shall require documented
review, version control, applicable authorization,
and appropriate regression testing.

---

## 48. Approval Record

| Role | Approval Responsibility | Status |
|---|---|---|
| TPRM Program Lead | Procedure development | Proposed |
| Information Security | Technical findings review | Pending |
| Enterprise Risk Management | Methodology review | Pending |
| Business Management | Ownership and remediation review | Pending |
| Legal and Regulatory Compliance | Applicable obligations review | Pending |
| Executive Risk Management Committee | Governance approval | Pending |

No actual corporate approval has been granted.

---

## 49. Document Revision History

| Version | Date | Description | Author |
|---|---|---|---|
| 1.0 | December 31, 2026 | Initial Enterprise Findings Management Procedure | Motunrayo Bamiro |

---

## Disclaimer

This procedure forms part of an independent professional
cybersecurity governance, risk management, compliance,
and GRC engineering portfolio.

Nexora Financial Group and all associated vendor
relationships, assessments, findings, remediation
activities, and governance decisions are fictional.

No actual confidential vendor information,
proprietary employer documentation, production
credentials, or customer records are included.

This procedure does not constitute regulatory
certification, actual enterprise authorization,
or production readiness.

---

**Developed by Motunrayo Bamiro, CISA**

Cybersecurity Governance | Enterprise Risk Management |
Third-Party Risk Management | Security Assurance |
GRC Engineering
