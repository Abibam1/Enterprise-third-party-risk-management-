# Nexora Financial Group
## Enterprise Third-Party Risk Management Standard Operating Procedures

---

## 1. Document Control

| Attribute | Details |
|---|---|
| Document ID | NFG-TPRM-SOP-001 |
| Document Title | Enterprise TPRM Standard Operating Procedures |
| Organization | Nexora Financial Group |
| Document Owner | Enterprise Risk and Information Security |
| Process Owner | TPRM Program Lead |
| Author | Motunrayo Bamiro, CISA |
| Executive Sponsor | Chief Information Security Officer |
| Approval Authority | Executive Risk Management Committee |
| Version | 1.0 |
| Status | Proposed - Pending Approval |
| Effective Date | Upon Authorized Approval |
| Review Frequency | Annually or Upon Material Change |
| Classification | Public - Simulated Portfolio |

### Related Documents

- [Enterprise TPRM Policy](tprm-policy.md)
- [TPRM Operating Standard](tprm-operating-standard.md)
- [Project Charter](../01-program-governance/project-charter.md)
- [Business Requirements Document](../01-program-governance/business-requirements.md)
- [Governance Operating Model](../01-program-governance/governance-operating-model.md)
- [Stakeholder Register](../01-program-governance/stakeholder-register.md)
- [Implementation Roadmap](../01-program-governance/program-implementation-roadmap.md)

## 2. Purpose

This document establishes standardized operational procedures for executing the Enterprise Third-Party Risk Management program throughout the third-party relationship lifecycle.

The procedures are designed to ensure consistent risk identification, assessment, classification, due diligence, remediation, approval, monitoring, reassessment, and termination.

Each procedure establishes accountable ownership, required inputs, execution steps, decision points, evidence requirements, and expected outputs.

## 3. Scope

These procedures apply to all in-scope third-party relationships across Nexora Financial Group.

Assessment activities shall be proportionate to:

- Inherent risk exposure.
- Business criticality.
- Service scope.
- Information sensitivity.
- Technology dependencies.
- Regulatory applicability.
- Contractual obligations.
- Residual risk exposure.

Applicable legal, regulatory, contractual, and approved governance requirements shall take precedence.

## 4. Operational Roles

| Role | Operational Responsibility |
|---|---|
| TPRM Program Lead | Program oversight, escalation, quality assurance, and performance management |
| TPRM Analyst | Assessment execution, evidence review, findings management, and documentation |
| Business Owner | Business justification, relationship ownership, and risk treatment participation |
| Procurement | Vendor intake, sourcing, and onboarding coordination |
| Information Security | Technical security assessment and control evaluation |
| Enterprise Risk Management | Risk oversight, methodology governance, and independent challenge |
| Legal | Contractual review and legal risk evaluation |
| Privacy Office | Privacy and data protection assessment |
| Compliance | Regulatory applicability and compliance oversight |
| Finance | Financial viability and commercial risk assessment |
| Security Operations | Incident response and security monitoring |
| GRC Engineering | Workflow automation, technical validation, and application maintenance |
| Internal Audit | Independent assurance |

Detailed accountability and approval permissions shall be defined in the RACI matrix and Delegation of Authority.

## 5. Third-Party Lifecycle Status Model

| Status | Description |
|---|---|
| Draft | Vendor intake initiated but not submitted |
| Submitted | Intake submitted for review |
| Intake Validation | Mandatory information under review |
| Pending Information | Required information remains outstanding |
| Inherent Risk Assessment | Initial risk assessment in progress |
| Classified | Vendor risk tier established |
| Due Diligence | Required assessments in progress |
| Control Evaluation | Security and other applicable controls under review |
| Residual Risk Assessment | Remaining risk exposure under evaluation |
| Pending Remediation | Required corrective actions remain outstanding |
| Pending Risk Decision | Authorized risk treatment decision required |
| Pending Contract Review | Contractual requirements under review |
| Pending Activation Approval | Required activation authorization outstanding |
| On Hold | Workflow progression temporarily blocked |
| Approved for Activation | Applicable governance requirements satisfied |
| Rejected | Relationship not authorized to proceed |
| Active | Vendor relationship operational |
| Under Reassessment | Periodic or event-driven assessment in progress |
| Pending Termination | Offboarding activities initiated |
| Terminated | Relationship concluded and offboarding completed |

Lifecycle status, assessment status, finding status, and risk acceptance status shall be maintained as separate record attributes.

An active vendor may undergo reassessment without automatically losing its active relationship status.

## 6. End-to-End Operational Workflow

```mermaid
flowchart TD
    A[Business Request] --> B[Vendor Intake]
    B --> C{Mandatory Information Complete?}
    C -->|No| D[Request Additional Information]
    D --> B
    C -->|Yes| E[Inherent Risk Assessment]
    E --> F[Vendor Risk Classification]
    F --> G[Risk-Based Due Diligence]
    G --> H[Control Effectiveness Evaluation]
    H --> I[Residual Risk Assessment]
    I --> J{Mandatory Gate Failure?}
    J -->|Yes| K[Hold and Escalate]
    K --> L{Authorized Resolution?}
    L -->|No| M[Reject or Remain on Hold]
    L -->|Yes| N[Risk Treatment Decision]
    J -->|No| N
    N --> O[Contractual Review]
    O --> P{Activation Authorized?}
    P -->|No| M
    P -->|Yes| Q[Vendor Activation]
    Q --> R[Continuous Monitoring]
    R --> S[Periodic or Event-Driven Reassessment]
    S --> T{Continue Relationship?}
    T -->|Yes| R
    T -->|No| U[Secure Offboarding]
    U --> V[Relationship Terminated]
```

Contractual review may occur in parallel with assessment activities.

All applicable mandatory governance gates shall be satisfied before production activation unless an explicitly permitted exception has received authorized approval.

Non-waivable legal and regulatory requirements cannot be bypassed.

---

## 7. SOP-001 - Vendor Intake and Business Justification

### Purpose

Ensure proposed third-party relationships are formally identified before engagement.

### Process Owner

Procurement and TPRM Operations.

### Trigger

- New vendor request.
- New software request.
- New service from an existing vendor.
- Material change to an existing relationship.
- Proposed AI service adoption.

### Required Inputs

- Vendor legal name.
- Service description.
- Business justification.
- Business owner.
- Business unit.
- Intended activation date.
- Data processing requirements.
- Technology integration requirements.
- Geographic exposure.
- Business criticality information.
- Applicable subcontractor dependencies.

### Execution Steps

1. Business owner submits the standardized intake request.
2. Procurement validates vendor identification and commercial information.
3. TPRM Analyst checks whether an existing vendor record is available.
4. Determine whether the request represents a new vendor or an additional service relationship.
5. Assign a unique intake identifier.
6. Validate mandatory intake fields.
7. Return incomplete requests to the requester.
8. Identify applicable specialist assessment requirements.
9. Assign an assessment owner.
10. Advance complete requests to inherent risk assessment.

### Decision Points

- Is mandatory information complete?
- Does an existing vendor record already exist?
- Is the proposed service materially different from an existing service?
- Is specialized privacy, AI, financial, or regulatory review required?

### Required Evidence

- Completed intake questionnaire.
- Business justification.
- Assigned business owner.
- Intake validation record.

### Expected Output

Validated vendor intake request ready for risk assessment.

### Traceability

POL-002; STD-003; FR-009 to FR-016.

---

## 8. SOP-002 - Vendor Inventory Management

### Purpose

Maintain accurate and traceable third-party relationship records.

### Process Owner

TPRM Operations.

### Execution Steps

1. Search the inventory for an existing vendor record.
2. Validate the vendor's legal identity.
3. Create a unique vendor identifier where necessary.
4. Create a separate service relationship identifier.
5. Record the accountable business owner.
6. Record service scope and contractual information.
7. Record relevant data classifications and technology dependencies.
8. Link assessment, findings, and risk acceptance records.
9. Validate lifecycle status.
10. Reconcile inventory records at least quarterly.
11. Investigate duplicate, incomplete, or unidentified active vendor records.
12. Assign remediation owners for material inventory discrepancies.

### Decision Points

- Is the record a duplicate?
- Is an accountable owner assigned?
- Does the vendor have multiple service relationships?
- Has an unauthorized active vendor been identified?

### Required Evidence

- Vendor inventory record.
- Ownership confirmation.
- Reconciliation results.
- Discrepancy resolution records.

### Expected Output

Accurate, centralized third-party inventory.

### Traceability

POL-001; STD-001 to STD-002; FR-001 to FR-008.

---

## 9. SOP-003 - Inherent Risk Assessment

### Purpose

Determine the level of risk associated with a third-party relationship before evaluating control effectiveness.

### Process Owner

TPRM Operations.

### Required Inputs

- Validated vendor intake.
- Service scope.
- Information classification.
- Business impact information.
- Technology integration details.
- Approved risk methodology.

### Execution Steps

1. Review the vendor's proposed services.
2. Identify affected business processes.
3. Evaluate information sensitivity.
4. Evaluate system and network access.
5. Identify privileged access requirements.
6. Evaluate regulatory exposure.
7. Assess business and operational dependencies.
8. Evaluate fourth-party exposure.
9. Identify geographic and concentration risks.
10. Evaluate applicable AI-related risks.
11. Record assessment responses and supporting rationale.
12. Calculate inherent risk using the applicable approved methodology.
13. Identify unanswered or uncertain assessment responses.
14. Obtain additional information or escalate material uncertainty.
15. Submit the assessment for required review.

### Governance Requirements

- Vendor security controls shall not reduce inherent risk.
- Missing information shall not automatically receive a low-risk rating.
- Scoring methodology versions shall be retained.
- Material assumptions shall be documented.

### Required Evidence

- Completed inherent risk assessment.
- Supporting rationale.
- Calculated risk score.
- Methodology version.
- Reviewer record where applicable.

### Expected Output

Documented inherent risk assessment.

### Traceability

POL-003; STD-005 to STD-006; FR-017 to FR-023.

---

## 10. SOP-004 - Vendor Classification and Tiering

### Purpose

Assign appropriate vendor governance and due diligence requirements.

### Process Owner

TPRM Operations.

### Execution Steps

1. Retrieve the completed inherent risk assessment.
2. Evaluate business criticality independently of residual risk.
3. Apply approved vendor classification thresholds.
4. Evaluate mandatory classification override conditions.
5. Determine the appropriate risk tier.
6. Document the classification rationale.
7. Obtain authorized review of material overrides.
8. Assign applicable due diligence requirements.
9. Assign the monitoring review frequency.
10. Establish the applicable reassessment interval.
11. Record the classification decision.

### Classification Matrix

| Tier | Classification | Monitoring | Reassessment |
|---|---|---|---|
| Tier 1 | Critical | Monthly | 12 Months |
| Tier 2 | High | Quarterly | 12 Months |
| Tier 3 | Medium | Semiannually | 24 Months |
| Tier 4 | Low | Annually | 36 Months |

More restrictive applicable requirements shall take precedence.

### Decision Points

- Does business criticality require an enhanced classification?
- Does a documented override apply?
- Has the classification received required review?

### Required Evidence

- Inherent risk assessment.
- Criticality assessment.
- Classification rationale.
- Override approval where applicable.

### Expected Output

Approved vendor classification and assigned assessment requirements.

### Traceability

POL-004; STD-007 to STD-008; FR-024 to FR-028.

---

## 11. SOP-005 - Security Due Diligence

### Purpose

Evaluate applicable third-party controls and obtain appropriate supporting evidence.

### Process Owner

TPRM Operations and Information Security.

### Execution Steps

1. Confirm the approved vendor classification.
2. Determine applicable due diligence requirements.
3. Select an appropriate assessment questionnaire.
4. Identify specialist review requirements.
5. Issue the questionnaire and evidence request.
6. Establish response expectations.
7. Monitor outstanding documentation.
8. Review questionnaire responses for completeness.
9. Evaluate supporting evidence.
10. Identify inconsistent or unsupported responses.
11. Request clarification or additional documentation.
12. Conduct specialist reviews where applicable.
13. Record identified security weaknesses.
14. Evaluate mandatory control requirements.
15. Document assessment conclusions.
16. Submit for required quality review.
17. Advance the assessment to residual risk evaluation.

### Typical Evidence

- Security questionnaires.
- SOC 1 and SOC 2 reports.
- ISO certification evidence.
- Penetration testing summaries.
- Security policies.
- Vulnerability management records.
- Business continuity plans.
- Disaster recovery testing evidence.
- Access management documentation.
- Incident response procedures.
- Privacy documentation.
- Subcontractor governance evidence.

### Decision Points

- Is evidence relevant to the assessed service?
- Is required evidence current and sufficient?
- Are mandatory controls adequately supported?
- Is specialist assessment required?

### Required Evidence

- Completed questionnaire.
- Evidence inventory.
- Assessment notes.
- Specialist assessment conclusions.
- Identified findings.

### Expected Output

Completed risk-based due diligence assessment.

### Traceability

POL-005; STD-009 to STD-014; FR-029 to FR-040.

---

## 12. SOP-006 - SOC 1 and SOC 2 Report Review

### Purpose

Evaluate independent assurance reports supporting third-party risk assessments.

### Process Owner

TPRM Operations and Information Security.

### Execution Steps

1. Identify the applicable assurance objectives.
2. Confirm whether the report is SOC 1 or SOC 2.
3. Confirm whether the report is Type I or Type II.
4. Verify vendor and service identification.
5. Review the independent auditor's opinion.
6. Review the reporting period.
7. Evaluate system and service scope.
8. Confirm whether relevant systems are included.
9. Review control objectives or applicable trust services criteria.
10. Evaluate identified testing exceptions.
11. Review management responses.
12. Identify applicable Complementary User Entity Controls.
13. Identify applicable Complementary Subservice Organization Controls.
14. Review the treatment of subservice organizations.
15. Identify coverage gaps and subsequent events.
16. Obtain bridge letters or alternative evidence where appropriate.
17. Assign applicable customer-side control responsibilities.
18. Record findings and assessment limitations.
19. Document the final assurance review conclusion.

### Decision Criteria

| Review Outcome | Required Action |
|---|---|
| Relevant and sufficient assurance | Record supported assessment conclusions |
| Scope limitation | Request supplemental evidence |
| Material control exception | Evaluate risk and create a finding |
| Modified auditor opinion | Escalate for additional review |
| Outdated reporting period | Evaluate coverage gaps |
| Missing applicable report | Evaluate appropriate alternative evidence |
| Unaddressed user entity control | Assign an accountable internal control owner |

An unmodified auditor opinion does not eliminate the need to evaluate service scope, exceptions, and complementary controls.

### Required Evidence

- SOC report review worksheet.
- Assurance report reference.
- Exception analysis.
- Complementary control mapping.
- Coverage gap analysis.
- Final review conclusion.

### Expected Output

Documented independent assurance assessment.

### Traceability

POL-005; STD-013 to STD-014; FR-031 to FR-033.

---

## 13. SOP-007 - Security Control and Evidence Evaluation

### Purpose

Determine whether applicable vendor security controls are appropriately designed, implemented, and operating.

### Process Owner

Information Security and TPRM Operations.

### Execution Steps

1. Identify applicable baseline security controls.
2. Determine control applicability based on service scope.
3. Review control descriptions.
4. Evaluate control design.
5. Evaluate available implementation evidence.
6. Evaluate operating effectiveness where evidence permits.
7. Assess evidence quality and relevance.
8. Record the appropriate control effectiveness rating.
9. Document the rationale for Not Applicable controls.
10. Identify unsupported or partially supported controls.
11. Evaluate compensating controls.
12. Identify mandatory control deficiencies.
13. Create findings where required.
14. Submit material conclusions for review.

### Evidence Ratings

- Verified.
- Partially Verified.
- Unverified.
- Not Applicable.

### Control Effectiveness Ratings

- Effective.
- Largely Effective.
- Partially Effective.
- Ineffective.
- Not Implemented.
- Not Assessed.
- Not Applicable.

Missing evidence shall not receive unsupported control effectiveness credit.

### Required Evidence

- Control assessment worksheet.
- Evidence references.
- Applicability rationale.
- Effectiveness ratings.
- Identified findings.

### Expected Output

Traceable security control effectiveness evaluation.

### Traceability

POL-006; STD-011 to STD-017; FR-041 to FR-044.

---

## 14. SOP-008 - Residual Risk Assessment

### Purpose

Determine the risk remaining after evaluating applicable controls and evidence.

### Process Owner

TPRM Operations.

### Execution Steps

1. Retrieve the inherent risk assessment.
2. Retrieve the applicable control assessment results.
3. Verify evidence quality ratings.
4. Evaluate control effectiveness for each applicable risk domain.
5. Identify material control deficiencies.
6. Evaluate compensating controls.
7. Apply the approved residual risk methodology.
8. Record individual risk domain conclusions.
9. Evaluate aggregate residual risk.
10. Identify material assessment uncertainty.
11. Evaluate mandatory control gate outcomes.
12. Document qualitative risk considerations.
13. Record the applicable methodology version.
14. Determine required escalation or risk treatment.
15. Submit for required quality review.

### Decision Points

- Has sufficient control evidence been obtained?
- Does a mandatory control gate remain unsatisfied?
- Does residual exposure exceed delegated risk tolerance?
- Is a formal risk acceptance decision required?

### Required Evidence

- Inherent risk assessment.
- Control evaluation records.
- Residual risk calculation.
- Assessment rationale.
- Mandatory gate results.
- Quality review record.

### Expected Output

Documented residual risk assessment and risk treatment recommendation.

### Traceability

POL-007; STD-018; FR-041 to FR-046.

---

## 15. SOP-009 - Findings and Remediation Management

### Purpose

Ensure identified deficiencies receive accountable, timely, and evidence-based remediation.

### Process Owner

TPRM Operations.

### Finding Status Model

- Open.
- Assigned.
- In Progress.
- Pending Validation.
- Closed.
- Risk Accepted.
- Overdue.

Overdue may also be maintained as a calculated indicator rather than an exclusive workflow status.

### Execution Steps

1. Create a unique finding identifier.
2. Associate the finding with the relevant vendor and service.
3. Identify the affected control or requirement.
4. Document the deficiency and supporting evidence.
5. Evaluate likelihood and business impact.
6. Assign finding severity.
7. Identify the accountable finding owner.
8. Establish required remediation actions.
9. Calculate the original remediation deadline.
10. Communicate the finding to relevant stakeholders.
11. Track remediation progress.
12. Escalate overdue or material findings.
13. Obtain remediation evidence.
14. Validate corrective action effectiveness.
15. Record the closure decision.
16. Reassess residual risk where appropriate.

### Remediation Targets

| Severity | Target |
|---|---|
| Critical | 15 calendar days |
| High | 30 calendar days |
| Medium | 90 calendar days |
| Low | 180 calendar days |

Deadlines are calculated from the formal finding issuance date.

### Escalation Requirements

| Severity | Initial Escalation |
|---|---|
| Critical | Immediately, no later than 24 hours |
| High | Within 2 business days |
| Medium | Within 5 business days |
| Low | Within 10 business days |

Critical findings require appropriate interim risk treatment.

Approved extensions shall preserve the original remediation deadline in historical records.

Risk acceptance shall not be represented as verified remediation.

### Required Evidence

- Finding record.
- Severity rationale.
- Remediation plan.
- Accountable owner.
- Due date.
- Escalation records.
- Closure evidence.

### Expected Output

Validated remediation or documented authorized risk treatment.

### Traceability

POL-008 to POL-009; STD-019 to STD-022; FR-047 to FR-053.

---

## 16. SOP-010 - Risk Acceptance and Escalation

### Purpose

Ensure residual risk acceptance occurs through authorized governance channels.

### Process Owner

Enterprise Risk Management and TPRM Operations.

### Execution Steps

1. Identify the unresolved residual risk.
2. Confirm the applicable policy or control requirement.
3. Evaluate business impact.
4. Obtain business justification.
5. Identify available compensating controls.
6. Determine whether the risk is eligible for acceptance.
7. Consult Legal and Compliance where applicable.
8. Identify the appropriate delegated approval authority.
9. Prepare the risk acceptance request.
10. Obtain required independent review.
11. Route the request to the authorized decision-maker.
12. Record approval, rejection, or required additional action.
13. Establish conditions and expiration dates.
14. Monitor the accepted risk.
15. Initiate reassessment before expiration.
16. Close, renew through authorization, or escalate the acceptance.

### Proposed Approval and Duration Matrix

| Risk Rating | Proposed Authority | Maximum Period |
|---|---|---|
| Low | Delegated Business Risk Owner | 365 days |
| Medium | Authorized Business Management | 180 days |
| High | Designated Executive Risk Owner with ERM and security review | 90 days |
| Critical | Executive Risk Management Committee or higher delegated authority | 30 days |

These durations are maximum proposed limits, not automatic approval periods.

### Prohibited Decisions

- Unauthorized risk acceptance.
- Automatic exception renewal.
- Acceptance of non-waivable legal or regulatory violations.
- Approval solely on the basis of a numerical risk score.

### Required Evidence

- Risk acceptance request.
- Business justification.
- Residual risk assessment.
- Compensating controls.
- Independent review where required.
- Authorized approval.
- Expiration date.
- Monitoring requirements.

### Expected Output

Documented and traceable risk treatment decision.

### Traceability

POL-010 to POL-011; STD-023 to STD-024; FR-054 to FR-059.

---

## 17. SOP-011 - Contractual Security Review

### Purpose

Ensure applicable contractual security, privacy, and resilience requirements are reviewed before authorized activation.

### Process Owner

Legal and Procurement.

### Execution Steps

1. Obtain the proposed vendor agreement.
2. Identify service scope and data processing activities.
3. Determine applicable security requirements.
4. Evaluate confidentiality provisions.
5. Evaluate data protection obligations.
6. Review security incident notification requirements.
7. Review audit and assurance rights.
8. Review applicable subcontractor obligations.
9. Evaluate business continuity provisions.
10. Review termination assistance requirements.
11. Review data return and destruction obligations.
12. Identify contractual deviations.
13. Obtain specialized Legal, Privacy, and Compliance review.
14. Document contractual exceptions.
15. Obtain required authorized decisions.
16. Record contractual security review status.

### Decision Points

- Are applicable security obligations addressed?
- Are material contractual deviations unresolved?
- Does the agreement require additional specialist review?
- Has the required contractual approval been obtained?

### Required Evidence

- Contractual security checklist.
- Reviewed contract reference.
- Documented deviations.
- Required approval records.

### Expected Output

Completed contractual risk and security review.

### Traceability

POL-012; STD-034; FR-072 to FR-077.

---

## 18. SOP-012 - Vendor Approval and Activation

### Purpose

Prevent unauthorized production activation of third-party services.

### Process Owner

Business Owner and Procurement.

### Execution Steps

1. Retrieve the complete vendor assessment record.
2. Confirm vendor inventory registration.
3. Verify accountable business ownership.
4. Confirm completed inherent risk assessment.
5. Confirm vendor classification.
6. Verify applicable due diligence completion.
7. Verify residual risk documentation.
8. Review open findings.
9. Evaluate mandatory control gate outcomes.
10. Verify required risk treatment decisions.
11. Verify contractual security review.
12. Confirm required quality reviews.
13. Confirm permitted exceptions are authorized and unexpired.
14. Submit the activation request to the authorized decision-maker.
15. Record the final activation decision.
16. Communicate the decision to relevant stakeholders.
17. Update vendor lifecycle status.
18. Establish monitoring and reassessment schedules.

### Activation Decision Categories

| Decision | Required Action |
|---|---|
| Approved | Proceed within documented authorization |
| Approved with Conditions | Proceed only within authorized conditions |
| On Hold | Resolve outstanding mandatory requirements |
| Rejected | Do not activate the proposed service |

Assessment completion does not constitute activation approval.

Automated recommendations shall not replace authorized approval.

### Required Evidence

- Activation checklist.
- Assessment conclusion.
- Governance gate results.
- Risk treatment approvals.
- Contractual review.
- Final activation authorization.

### Expected Output

Authorized activation, conditional approval, documented hold, or rejection.

### Traceability

POL-013; STD-016; STD-035; BR-004; RULE-011.

---

## 19. SOP-013 - Continuous Monitoring

### Purpose

Identify and evaluate changes in third-party risk exposure throughout active relationships.

### Process Owner

TPRM Operations.

### Execution Steps

1. Retrieve the active vendor inventory.
2. Identify vendors due for monitoring review.
3. Review relevant external security indicators.
4. Review reported third-party incidents.
5. Review open security findings.
6. Review expiring assurance reports.
7. Review certification validity.
8. Review expiring risk acceptance records.
9. Evaluate material service changes.
10. Evaluate financial viability concerns where applicable.
11. Review material fourth-party dependencies.
12. Identify operational resilience concerns.
13. Document monitoring results.
14. Evaluate changes in risk exposure.
15. Create findings or escalation records as appropriate.
16. Initiate event-driven reassessment when warranted.

### Monitoring Frequencies

| Tier | Minimum Review Frequency |
|---|---|
| Critical | Monthly |
| High | Quarterly |
| Medium | Semiannually |
| Low | Annually |

Event-driven monitoring applies across relevant vendor tiers.

External security ratings shall be investigated and shall not independently establish control failure or effectiveness.

### Required Evidence

- Monitoring record.
- Supporting risk indicators.
- Findings or incident references.
- Escalation records.
- Reassessment decision.

### Expected Output

Updated and documented third-party risk visibility.

### Traceability

POL-014; STD-025; FR-060 to FR-066.

---

## 20. SOP-014 - Periodic and Event-Driven Reassessment

### Purpose

Reevaluate vendor risk exposure at defined intervals and following material changes.

### Process Owner

TPRM Operations.

### Execution Steps

1. Retrieve the approved vendor classification.
2. Identify the most recent qualifying assessment completion date.
3. Calculate the reassessment due date.
4. Generate scheduled notifications.
5. Confirm the current service scope.
6. Validate business ownership.
7. Identify material changes since the previous assessment.
8. Review historical findings and risk acceptances.
9. Obtain updated assessment responses.
10. Obtain applicable updated supporting evidence.
11. Reevaluate inherent risk.
12. Confirm or revise vendor classification.
13. Reevaluate control effectiveness.
14. Recalculate residual risk.
15. Identify new or outstanding findings.
16. Obtain required risk treatment decisions.
17. Complete applicable quality review.
18. Finalize the reassessment.
19. Establish the next reassessment date.
20. Preserve historical assessment records.

### Reassessment Intervals

| Tier | Maximum Standard Interval |
|---|---|
| Critical | 12 months |
| High | 12 months |
| Medium | 24 months |
| Low | 36 months |

### Notification Schedule

- 90 days before reassessment is due.
- 60 days before reassessment is due.
- 30 days before reassessment is due.
- On the due date.
- When reassessment becomes overdue.

### Event-Driven Triggers

- Material security incidents.
- Significant control failures.
- Changes in data processing.
- New privileged access requirements.
- Changes in service scope.
- Significant subcontractor changes.
- Financial deterioration.
- Increased business criticality.
- New AI capabilities.
- Material regulatory changes.

An event-driven review shall not automatically reset the periodic reassessment schedule unless it satisfies the qualifying assessment requirements.

### Required Evidence

- Previous assessment record.
- Updated assessment responses.
- Updated evidence.
- Risk comparison.
- Final reassessment conclusion.

### Expected Output

Updated risk profile and documented reassessment schedule.

### Traceability

POL-015; STD-026 to STD-028; FR-067 to FR-071.

---

## 21. SOP-015 - Third-Party Incident Management

### Purpose

Coordinate assessment and governance activities associated with third-party security or operational incidents.

### Process Owner

Security Operations, supported by TPRM Operations.

### Execution Steps

1. Receive or identify a potential third-party incident.
2. Record the incident and associated vendor relationship.
3. Notify the authorized incident response function.
4. Identify affected business services.
5. Identify potentially affected systems and information.
6. Determine preliminary business impact.
7. Confirm incident ownership.
8. Review contractual notification obligations.
9. Engage Legal, Privacy, and Compliance where applicable.
10. Coordinate vendor communications through authorized channels.
11. Track incident investigation and corrective actions.
12. Evaluate changes in third-party risk exposure.
13. Determine whether event-driven reassessment is required.
14. Escalate material incidents.
15. Track remediation and recovery activities.
16. Obtain applicable closure evidence.
17. Update assessment and monitoring records.
18. Record lessons learned.

Actual incident response and notification timelines shall follow the enterprise incident response plan and applicable obligations.

### Required Evidence

- Incident record.
- Business impact assessment.
- Notification records.
- Corrective action records.
- Reassessment decision.
- Incident closure reference.

### Expected Output

Coordinated incident governance and updated vendor risk exposure.

### Traceability

POL-016; STD-029; FR-061; FR-066.

---

## 22. SOP-016 - Fourth-Party and Concentration Risk Assessment

### Purpose

Identify material dependencies introduced through subcontractors, common providers, technologies, and geographic locations.

### Process Owner

Enterprise Risk Management and TPRM Operations.

### Execution Steps

1. Identify vendors with material subcontractor dependencies.
2. Obtain available subcontractor information.
3. Document services performed by subcontractors.
4. Identify information processing activities.
5. Identify hosting and geographic dependencies.
6. Evaluate common infrastructure providers.
7. Evaluate service substitutability.
8. Identify shared dependencies across critical vendors.
9. Evaluate potential correlated service disruptions.
10. Review applicable subcontractor security governance.
11. Assess available contingency arrangements.
12. Document material concentration exposure.
13. Escalate significant dependency risks.
14. Assign mitigation or contingency planning activities.
15. Review material concentrations at least quarterly.

### Required Evidence

- Fourth-party dependency register.
- Vendor relationship mapping.
- Concentration risk analysis.
- Contingency planning records.
- Risk treatment decisions.

### Expected Output

Documented supply chain dependencies and concentration risk visibility.

### Traceability

POL-017; STD-030 to STD-031; BR-014.

---

## 23. SOP-017 - Artificial Intelligence Vendor Assessment

### Purpose

Evaluate security, privacy, operational, legal, and governance risks introduced by third-party AI services.

### Process Owner

AI Governance, Information Security, and TPRM Operations.

### Execution Steps

1. Identify the intended AI use case.
2. Determine the business owner.
3. Identify model and infrastructure providers.
4. Identify information submitted to the AI service.
5. Determine applicable data classifications.
6. Evaluate data retention and deletion practices.
7. Evaluate whether organizational information is used for model training.
8. Evaluate access management requirements.
9. Review tenant isolation and data confidentiality.
10. Evaluate prompt injection and data leakage risks.
11. Review available security testing evidence.
12. Evaluate model reliability and limitations.
13. Evaluate human oversight requirements.
14. Review intellectual property considerations.
15. Identify relevant subcontractor dependencies.
16. Evaluate applicable regulatory obligations.
17. Record AI-specific findings.
18. Evaluate residual risk.
19. Obtain required AI governance and security decisions.
20. Establish monitoring and reassessment requirements.

### Decision Points

- Is the intended use case authorized?
- Will restricted information be processed?
- Are data retention and training practices acceptable?
- Are applicable human oversight controls established?
- Are mandatory security or privacy requirements unsatisfied?

### Required Evidence

- AI vendor assessment.
- Approved use case.
- Data flow information.
- Security and privacy documentation.
- AI governance review.
- Risk treatment decisions.

### Expected Output

Documented AI vendor risk assessment and authorization recommendation.

### Traceability

POL-018; STD-032; CR-011.

---

## 24. SOP-018 - Vendor Termination and Offboarding

### Purpose

Ensure third-party relationships are terminated securely and contractual obligations are appropriately addressed.

### Process Owner

Business Owner and Procurement.

### Execution Steps

1. Receive the authorized termination request.
2. Confirm vendor and service relationship identification.
3. Review contractual termination requirements.
4. Identify affected business services.
5. Establish transition requirements.
6. Identify active user and privileged accounts.
7. Identify API credentials and service accounts.
8. Identify network and application integrations.
9. Coordinate access revocation.
10. Coordinate termination of technology integrations.
11. Determine applicable data retention obligations.
12. Coordinate authorized data return or destruction.
13. Obtain appropriate data disposition evidence.
14. Review outstanding contractual obligations.
15. Evaluate unresolved findings and risk acceptances.
16. Confirm completion of transition activities.
17. Obtain applicable control owner confirmations.
18. Obtain authorized offboarding approval.
19. Update lifecycle status.
20. Retain required historical records.

### Offboarding Checklist

| Control Activity | Required Status |
|---|---|
| Business termination authorization | Verified |
| User access revocation | Verified or Not Applicable |
| Privileged access revocation | Verified or Not Applicable |
| API credential revocation | Verified or Not Applicable |
| Network disconnection | Verified or Not Applicable |
| Application integration removal | Verified or Not Applicable |
| Data return or destruction | Verified or authorized retention documented |
| Contractual obligations | Reviewed |
| Business transition | Completed or Not Applicable |
| Historical records | Retained |
| Final approval | Recorded |

Required data retention and legal hold obligations shall be evaluated before destruction.

### Required Evidence

- Termination request.
- Offboarding checklist.
- Access revocation evidence.
- Data disposition records.
- Contractual review.
- Final approval.

### Expected Output

Securely terminated and documented third-party relationship.

### Traceability

POL-020; STD-036; FR-078 to FR-083.

---

## 25. SOP-019 - Assessment Quality Assurance

### Purpose

Ensure assessment conclusions are complete, consistent, defensible, and appropriately supported.

### Process Owner

TPRM Program Lead and authorized secondary reviewers.

### Execution Steps

1. Identify assessments requiring secondary review.
2. Assign an authorized reviewer.
3. Verify assessment completeness.
4. Validate vendor classification.
5. Review assessment methodology application.
6. Evaluate supporting evidence.
7. Validate control applicability determinations.
8. Review control effectiveness conclusions.
9. Validate residual risk calculations.
10. Evaluate finding severity.
11. Review mandatory governance gate outcomes.
12. Verify risk treatment and approval authority.
13. Identify assessment deficiencies.
14. Return incomplete or incorrect assessments for correction.
15. Validate corrective actions.
16. Record the quality review conclusion.
17. Track recurring assessment errors.
18. Recommend methodology or training improvements.

### Quality Review Coverage

| Assessment Category | Required Coverage |
|---|---|
| Critical | 100% independent secondary review |
| High | 100% secondary review |
| Medium | At least 20% risk-based sample |
| Low | At least 10% risk-based sample |
| Mandatory Control Failures | 100% |
| Material Risk Acceptance Requests | 100% |

A required independent secondary reviewer shall not review their own assessment work.

### Required Evidence

- Quality assurance checklist.
- Reviewer identification.
- Identified deficiencies.
- Correction records.
- Final review conclusion.

### Expected Output

Validated assessment quality and documented improvement opportunities.

### Traceability

POL-022; STD-037; BR-005; BR-017.

---

## 26. SOP-020 - Executive Reporting

### Purpose

Translate operational third-party risk information into actionable management and executive reporting.

### Process Owner

TPRM Program Lead.

### Execution Steps

1. Establish the reporting period.
2. Retrieve relevant vendor inventory records.
3. Retrieve assessment and reassessment records.
4. Retrieve findings and remediation records.
5. Retrieve risk acceptance records.
6. Retrieve incident and monitoring records.
7. Validate source data completeness.
8. Calculate approved performance and risk indicators.
9. Reconcile calculated metrics against source records.
10. Identify material risk trends.
11. Identify risk appetite and tolerance breaches.
12. Evaluate critical vendor and concentration exposure.
13. Prepare executive dashboard outputs.
14. Document significant changes and management recommendations.
15. Review reporting accuracy.
16. Submit reports to appropriate governance stakeholders.
17. Record management decisions and assigned actions.
18. Retain approved reporting records.

### Minimum Reporting Metrics

| Metric ID | Metric | Proposed Target |
|---|---|---|
| KPI-001 | Critical vendor ownership coverage | 100% |
| KPI-002 | On-time reassessment completion | At least 95% |
| KPI-003 | Authorized material risk acceptance coverage | 100% |
| KPI-004 | Required quality review completion | 100% |
| KPI-005 | Critical finding escalation compliance | 100% |
| KRI-001 | Unauthorized vendor activations | Zero |
| KRI-002 | Expired unreviewed risk acceptances | Zero |
| KRI-003 | Overdue critical findings without authorized treatment | Zero |
| KRI-004 | Critical vendors without assigned owners | Zero |
| KCI-001 | Automated scoring validation | All required tests passed |

Management reporting shall occur monthly.

Material exposures shall be escalated outside the routine reporting cycle.

### Required Evidence

- Source data references.
- Metric calculation records.
- Dashboard outputs.
- Reporting review records.
- Management decisions.
- Assigned corrective actions.

### Expected Output

Accurate, traceable, and actionable executive risk reporting.

### Traceability

POL-025; STD-039; RR-001 to RR-014.

---

## 27. Operational Record Identification

The following proposed identifier conventions support record traceability.

| Record Type | Example Identifier |
|---|---|
| Vendor | VND-000001 |
| Service Relationship | SVC-000001 |
| Intake Request | INT-000001 |
| Assessment | ASM-000001 |
| Evidence | EVD-000001 |
| Finding | FND-000001 |
| Remediation | REM-000001 |
| Risk Acceptance | RA-000001 |
| Exception | EXC-000001 |
| Incident | INC-000001 |
| Monitoring Event | MON-000001 |
| Offboarding | OFF-000001 |
| Quality Review | QA-000001 |

Identifiers shall remain unique within their applicable record types.

Records shall maintain appropriate relationships to vendor and service identifiers.

## 28. Workflow Transition Controls

| Transition | Required Validation |
|---|---|
| Draft to Submitted | Mandatory intake information |
| Intake to Assessment | Valid vendor and service identification |
| Assessment to Classification | Completed inherent risk evaluation |
| Classification to Due Diligence | Assigned vendor tier |
| Due Diligence to Residual Risk | Required assessment and control evaluation |
| Residual Risk to Approval | Documented risk conclusion and required review |
| Approval to Activation | Mandatory governance gates and authorized approval |
| Active to Termination | Authorized termination request |
| Termination to Closed | Applicable offboarding evidence and approval |

Invalid transitions shall be rejected or escalated.

Automation shall preserve the distinction between recommendations and authorized decisions.

## 29. Operational Automation Mapping

| Procedure | Proposed Automation Capability |
|---|---|
| SOP-001 | Intake field validation and workflow routing |
| SOP-002 | Unique record generation and duplicate detection |
| SOP-003 | Inherent risk calculation |
| SOP-004 | Tier recommendation and override identification |
| SOP-005 | Risk-based questionnaire selection |
| SOP-006 | Structured SOC review checklist |
| SOP-007 | Control and evidence rating validation |
| SOP-008 | Residual risk calculation |
| SOP-009 | Finding deadline calculation and overdue detection |
| SOP-010 | Approval routing and risk acceptance expiration |
| SOP-011 | Contractual review requirement tracking |
| SOP-012 | Mandatory activation gate validation |
| SOP-013 | Monitoring schedule calculation |
| SOP-014 | Reassessment scheduling and notifications |
| SOP-015 | Incident record creation and routing recommendations |
| SOP-016 | Dependency mapping and concentration analysis |
| SOP-017 | AI assessment requirement selection |
| SOP-018 | Offboarding checklist generation |
| SOP-019 | Quality review requirement identification |
| SOP-020 | Dashboard and metric calculation |

This mapping defines proposed automation capabilities.

It does not represent completed technical implementation.

## 30. Operational Audit Trail Requirements

Material operational activities shall maintain traceable records containing:

- Unique event identifier.
- Associated record identifier.
- Event type.
- Date and time.
- Responsible user or role.
- Previous record value where applicable.
- Updated record value where applicable.
- Supporting rationale.
- Approval reference where applicable.
- Methodology or configuration version.

Audit records shall be protected against unauthorized alteration.

The portfolio prototype will demonstrate selected traceability capabilities using synthetic data.

Production-grade audit logging and access controls require separate implementation and validation.

## 31. Operational Service-Level Management

TPRM Operations shall monitor:

- Outstanding vendor intake requests.
- Pending assessments.
- Aging evidence requests.
- Overdue findings.
- Expiring risk acceptances.
- Overdue reassessments.
- Pending contractual reviews.
- Pending activation decisions.
- Outstanding offboarding activities.
- Assessment quality review completion.

Assessment processing targets shall be established after validating workload, complexity, staffing capacity, and baseline performance.

Service-level targets shall not override mandatory security or regulatory requirements.

## 32. Records Retention and Information Protection

Operational records shall be retained according to applicable organizational retention schedules and legal, contractual, and regulatory requirements.

Access to confidential vendor records shall be restricted to authorized individuals.

Applicable legal holds shall supersede ordinary record disposal activities.

The public portfolio repository shall contain fictional vendor records, synthetic data, and original assessment templates only.

Actual confidential SOC reports, proprietary questionnaires, employer records, credentials, and production information shall not be included.

## 33. Procedure Testing Requirements

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| SOP-TC-001 | Submit incomplete vendor intake | Mandatory validation prevents progression |
| SOP-TC-002 | Submit duplicate vendor information | Existing record is identified or flagged |
| SOP-TC-003 | Evaluate inherent risk | Control effectiveness does not reduce inherent risk |
| SOP-TC-004 | Identify critical business dependency | Applicable classification override is evaluated |
| SOP-TC-005 | Submit insufficient control evidence | Unsupported effectiveness credit is prevented |
| SOP-TC-006 | Identify required privileged MFA failure | Standard activation is blocked |
| SOP-TC-007 | Issue a critical finding | Correct deadline and escalation requirements are generated |
| SOP-TC-008 | Attempt unauthorized risk acceptance | Target enterprise workflow rejects approval |
| SOP-TC-009 | Identify expired risk acceptance | Record is flagged for review |
| SOP-TC-010 | Attempt unauthorized activation | Workflow progression is prevented |
| SOP-TC-011 | Calculate reassessment due date | Correct tier-based interval is applied |
| SOP-TC-012 | Identify material vendor incident | Event-driven reassessment is considered |
| SOP-TC-013 | Identify common critical subcontractor | Concentration risk is flagged for evaluation |
| SOP-TC-014 | Submit AI vendor intake | Applicable AI assessment requirements are identified |
| SOP-TC-015 | Attempt incomplete offboarding | Final closure is prevented |
| SOP-TC-016 | Assign assessor as independent reviewer | Segregation of duties violation is identified |
| SOP-TC-017 | Generate executive metrics | Calculations reconcile with source data |
| SOP-TC-018 | Change scoring configuration | Historical methodology versions remain traceable |

Test execution results shall be documented during implementation.

These scenarios are proposed validation requirements and have not yet been executed.

## 34. Procedure Review and Maintenance

These procedures shall be reviewed:

- At least annually.
- Following material policy or standard changes.
- Following significant third-party incidents.
- Following material regulatory changes.
- Following significant audit findings.
- Following methodology changes.
- Following material automation changes.
- Following recurring operational deficiencies.

All material procedure changes shall follow the established change management process.

## 35. Approval and Authorization

| Approval Authority | Status |
|---|---|
| Executive Risk Management Committee | Pending - Simulated |
| Chief Information Security Officer | Pending - Simulated |
| Enterprise Risk Management | Pending - Simulated |
| Procurement Leadership | Pending - Simulated |
| Legal and Compliance | Pending - Simulated |
| TPRM Program Lead | Draft Prepared |

## 36. Document Revision History

| Version | Author | Description |
|---|---|---|
| 1.0 | Motunrayo Bamiro | Initial enterprise TPRM standard operating procedures |

---

## Portfolio Disclaimer

This document is part of an independent professional cybersecurity portfolio developed for Nexora Financial Group, a fictional financial services organization.

All workflows, stakeholders, record identifiers, approval structures, remediation targets, operational requirements, and assessment scenarios are simulated.

The proposed procedures and automation mappings do not represent an approved organizational policy, actual production implementation, or independently validated enterprise program.

No confidential employer information, proprietary questionnaires, or actual third-party assessment records are included.

---

**Developed by Motunrayo Bamiro, CISA**

Cybersecurity Governance | Third-Party Risk Management | GRC Engineering | Security Assurance | Process Automation
