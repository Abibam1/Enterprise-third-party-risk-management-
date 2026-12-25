# Nexora Financial Group
## Enterprise Third-Party Risk Management Delegation of Authority

---

## 1. Document Control

| Attribute | Details |
|---|---|
| Document ID | NFG-TPRM-DOA-001 |
| Document Title | Enterprise TPRM Delegation of Authority |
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
- [TPRM Standard Operating Procedures](tprm-operating-procedures.md)
- [RACI Matrix](raci-matrix.md)
- [Project Charter](../01-program-governance/project-charter.md)
- [Business Requirements Document](../01-program-governance/business-requirements.md)
- [Governance Operating Model](../01-program-governance/governance-operating-model.md)
- [Stakeholder Register](../01-program-governance/stakeholder-register.md)

## 2. Purpose

This document establishes the delegated decision-making authority, approval limitations, escalation requirements, and authorization controls governing the Enterprise Third-Party Risk Management program.

The Delegation of Authority ensures that third-party risk decisions are made by appropriately authorized individuals or governance bodies within established enterprise risk appetite, regulatory obligations, and accountability requirements.

It also provides the governance foundation for approval workflow automation, role-based access control, segregation of duties, and authorization validation.

## 3. Objectives

- Establish clear decision-making authority.
- Prevent unauthorized risk acceptance.
- Define approval limitations based on risk exposure.
- Establish consistent escalation requirements.
- Prevent unauthorized third-party activation.
- Maintain appropriate segregation of duties.
- Establish controlled temporary delegation.
- Preserve independent risk oversight.
- Establish traceable approval decisions.
- Support regulatory accountability and audit readiness.
- Enable controlled approval workflow automation.
- Prevent circumvention of mandatory governance requirements.

## 4. Scope

This document applies to all in-scope third-party relationships and associated decision-making activities across Nexora Financial Group.

Covered decisions include:

- Enterprise TPRM policy approval.
- Operating standard approval.
- Risk assessment methodology approval.
- Vendor classification overrides.
- Residual risk acceptance.
- Mandatory control exceptions.
- Remediation deadline extensions.
- Contractual security exceptions.
- Vendor activation and conditional activation.
- Event-driven reassessment decisions.
- Finding closure.
- Vendor termination.
- Application authorization.
- Risk scoring configuration changes.
- Technical release authorization.
- Temporary delegation of authority.

## 5. Definitions

| Term | Definition |
|---|---|
| Delegation of Authority | Formal assignment of decision-making authority within defined limits. |
| Approver | An individual or governance body authorized to make a specified decision. |
| Risk Owner | Individual accountable for managing a particular business risk. |
| Risk Acceptance | Authorized decision to retain identified residual risk. |
| Approval Limit | Maximum scope, duration, or risk exposure an approver may authorize. |
| Delegation | Temporary or permanent assignment of specified authority. |
| Exception | Authorized deviation from an applicable policy, standard, or control requirement. |
| Quorum | Minimum eligible committee participation required for a valid decision. |
| Conflict of Interest | Circumstance that may impair objective decision-making. |
| Non-Waivable Requirement | Legal, regulatory, or governance requirement that cannot be bypassed through ordinary risk acceptance. |
| Conditional Approval | Authorization subject to documented restrictions or required actions. |
| Compensating Control | Alternative control intended to address an identified risk exposure. |

## 6. Delegation of Authority Principles

| ID | Governance Principle |
|---|---|
| DOA-001 | All material risk decisions shall be made by authorized individuals or governance bodies. |
| DOA-002 | Approval authority shall be explicitly documented. |
| DOA-003 | Authority shall remain within assigned organizational and risk limits. |
| DOA-004 | Higher job titles shall not automatically confer unrestricted approval authority. |
| DOA-005 | Application permissions shall not independently establish business approval authority. |
| DOA-006 | Material risk acceptance shall remain separate from assessment execution. |
| DOA-007 | Non-waivable legal and regulatory requirements shall not be overridden. |
| DOA-008 | Approval decisions shall be documented and traceable. |
| DOA-009 | Expired delegations shall not remain valid. |
| DOA-010 | Temporary delegation shall not exceed the original authority's limits. |
| DOA-011 | Conflicts of interest shall be disclosed and appropriately addressed. |
| DOA-012 | Automated recommendations shall not replace authorized human decisions. |
| DOA-013 | Risk acceptance shall not automatically authorize vendor activation. |
| DOA-014 | Approval decisions shall apply only to the documented scope and conditions. |
| DOA-015 | Material changes shall trigger reevaluation of existing authorization. |

## 7. Enterprise Approval Hierarchy

```mermaid
flowchart TD
    BRC[Board Risk Committee]
    ERMC[Executive Risk Management Committee]
    ERA[Designated Executive Risk Approver]
    BRA[Authorized Business Risk Approver]
    BO[Delegated Business Risk Owner]
    TPL[TPRM Program Lead]
    TPA[TPRM Analyst]

    BRC --> ERMC
    ERMC --> ERA
    ERA --> BRA
    BRA --> BO

    TPA --> TPL
    TPL -. Risk Recommendation and Routing .-> BO
    TPL -. Escalation .-> BRA
    TPL -. Escalation .-> ERA
    TPL -. Material Risk Escalation .-> ERMC
```

The diagram represents proposed decision escalation levels and does not establish actual organizational reporting relationships.

Each decision-maker must possess documented authority for the specific decision under consideration.

## 8. Approval Authority Levels

| Level | Authority | General Decision Scope |
|---|---|---|
| L0 | TPRM Analyst | Assessment execution and risk recommendations |
| L1 | TPRM Program Lead | Operational oversight and assessment review |
| L2 | Delegated Business Risk Owner | Low residual risk within assigned scope |
| L3 | Authorized Business Risk Approver | Medium residual risk within delegated limits |
| L4 | Designated Executive Risk Approver | High residual risk within delegated limits |
| L5 | Executive Risk Management Committee | Critical residual risk within committee authority |
| L6 | Board Risk Committee | Matters exceeding delegated executive authority, subject to its charter |

These levels are proposed authorization categories.

They shall not be interpreted as automatic inheritance of all lower-level permissions.

## 9. Residual Risk Acceptance Authority Matrix

### DOA-016 - Risk Acceptance Limits

| Residual Risk | Primary Approval Authority | Required Review | Maximum Acceptance Period |
|---|---|---|---|
| Low | Delegated Business Risk Owner | Documented assessment conclusion | 365 calendar days |
| Medium | Authorized Business Risk Approver | TPRM review | 180 calendar days |
| High | Designated Executive Risk Approver | Independent ERM and Information Security review | 90 calendar days |
| Critical | Executive Risk Management Committee or higher authorized body | ERM, CISO, and applicable specialist review | 30 calendar days |
| Non-Waivable Violation | No ordinary risk acceptance authority | Legal and Compliance determination | Not permitted |

The acceptance period begins on the effective date of the authorized risk decision.

Acceptance periods represent maximum proposed limits and shall not be interpreted as automatic entitlements.

Shorter acceptance periods shall apply when justified by:

- Business criticality.
- Exposure to sensitive information.
- Control deficiencies.
- Regulatory obligations.
- Contractual obligations.
- Operational resilience requirements.
- Availability of compensating controls.
- Planned remediation timelines.

Requests exceeding the maximum permitted duration shall be returned for revision or escalated for a formal governance change.

Escalation alone shall not authorize an extension beyond approved policy limits.

## 10. Risk Approval Eligibility

### DOA-017 - Mandatory Approval Conditions

Before approving a risk acceptance request, the authorized decision-maker shall verify:

1. The vendor and service relationship are identified.
2. The accountable business risk owner is documented.
3. The inherent and residual risks are documented.
4. Applicable findings are recorded.
5. The business justification is sufficient.
6. Relevant compensating controls have been evaluated.
7. Required independent reviews have been completed.
8. The risk is eligible for acceptance.
9. The requested duration is within authorized limits.
10. Applicable mandatory control requirements have been evaluated.
11. Regulatory and contractual restrictions have been considered.
12. The approver possesses valid delegated authority.
13. Applicable segregation of duties requirements are satisfied.
14. Monitoring and remediation conditions are established.
15. The approval decision can be recorded and retained.

Failure to satisfy a mandatory condition shall prevent standard approval progression.

## 11. Vendor Risk Tier Versus Residual Risk

### DOA-018 - Independent Classification and Approval

Vendor criticality and residual risk shall be treated as related but distinct characteristics.

| Vendor Risk Tier | Residual Risk | Proposed Acceptance Authority |
|---|---|---|
| Critical | Low | Delegated Business Risk Owner, subject to applicable critical-service governance requirements |
| Critical | High | Designated Executive Risk Approver |
| High | Medium | Authorized Business Risk Approver |
| Medium | High | Designated Executive Risk Approver |
| Low | Critical | Executive Risk Management Committee |

Residual risk shall establish the minimum risk acceptance authority.

Vendor criticality, mandatory control failures, regulatory exposure, and concentration risk may require additional review or higher-level approval.

A low residual risk rating shall not automatically remove critical vendor oversight requirements.

Where multiple approval requirements apply, all applicable approvals shall be obtained.

## 12. Governance Document Approval Matrix

### DOA-019 - Governance Authorization

| Decision ID | Governance Decision | Approval Authority | Required Consultation |
|---|---|---|---|
| AUTH-001 | Approve enterprise risk appetite | Board Risk Committee within delegated authority | CRO, ERM, CISO |
| AUTH-002 | Approve project charter | Executive Sponsor | ERM, PMO |
| AUTH-003 | Approve enterprise TPRM policy | Executive Risk Management Committee | CISO, CRO, Legal, Compliance |
| AUTH-004 | Approve operating standard | Executive Risk Management Committee | TPRM Lead, ERM, Information Security |
| AUTH-005 | Approve material operating procedures | Executive Risk Management Committee | TPRM Lead and relevant control owners |
| AUTH-006 | Approve risk scoring methodology | Executive Risk Management Committee | ERM, Information Security, TPRM Lead |
| AUTH-007 | Approve material RACI changes | Executive Risk Management Committee | Affected functional leadership |
| AUTH-008 | Approve Delegation of Authority | Executive Risk Management Committee within superior governance limits | CRO, CISO, Legal |
| AUTH-009 | Approve material program scope changes | Executive Risk Management Committee | Executive Sponsor, PMO, ERM |
| AUTH-010 | Approve routine administrative document updates | TPRM Program Lead | Applicable document owners |

Material policy changes shall not be classified as administrative updates to avoid formal approval requirements.

## 13. Vendor Classification Override Authority

### DOA-020 - Classification Governance

| Override Scenario | Proposed Authority | Required Review |
|---|---|---|
| Increase classification due to identified risk | TPRM Program Lead | TPRM Analyst and relevant specialist |
| Decrease classification within approved methodology | TPRM Program Lead | Independent secondary reviewer |
| Remove critical vendor designation | TPRM Program Lead following ERM concurrence | Business Owner, BCM, Information Security |
| Override mandatory criticality criteria | Authorized governance authority where explicitly permitted | ERM, Business Owner, Compliance where applicable |
| Override resulting from a methodology defect | Executive Risk Management Committee for material methodology changes | ERM and GRC Engineering |

All classification overrides shall include:

- Original classification.
- Proposed classification.
- Supporting rationale.
- Applicable methodology version.
- Business impact.
- Supporting evidence.
- Reviewer identity.
- Authorized decision.
- Effective date.

Classification shall not be reduced solely to shorten assessment timelines or avoid due diligence requirements.

## 14. Mandatory Control Gate Authority

### DOA-021 - Mandatory Control Exceptions

Mandatory control failures shall prevent standard vendor activation until appropriately resolved.

| Gate ID | Condition | Required Resolution |
|---|---|---|
| MCG-001 | Missing accountable business owner | Assign an accountable owner |
| MCG-002 | Missing required risk assessment | Complete required assessment or obtain an explicitly permitted, time-limited exception supported by documented minimum risk evaluation |
| MCG-003 | Unauthorized access to sensitive information | Remove unauthorized access or establish valid authorization and required safeguards |
| MCG-004 | Missing required privileged access MFA | Implement required control or obtain permitted security exception and risk approval |
| MCG-005 | Inadequate protection of restricted information | Remediate exposure or establish approved compensating controls where permissible |
| MCG-006 | Missing applicable incident notification obligations | Resolve contractual deficiency or obtain permissible contractual exception |
| MCG-007 | Unresolved material regulatory noncompliance | Legal and Compliance determination and required resolution |
| MCG-008 | Unresolved critical security findings | Formal escalation and authorized treatment |
| MCG-009 | Missing required resilience capabilities | Establish appropriate resilience arrangements or authorized treatment where permitted |
| MCG-010 | Missing authorized risk treatment decision | Obtain required decision |
| MCG-011 | Unauthorized policy exception | Obtain valid authorization or reject exception |
| MCG-012 | Incomplete contractual security approval | Obtain required contractual authorization |

A mandatory control gate shall not be treated as satisfied merely because a risk acceptance request has been submitted.

An approved exception shall identify the specific gate, permitted deviation, compensating controls, scope, expiration date, and approval authority.

Missing ownership and missing required approval authority shall not be bypassed through ordinary exceptions.

Non-waivable legal and regulatory requirements shall remain ineligible for internal override.

## 15. Policy Exception Approval Authority

### DOA-022 - Exception Authorization

| Exception Category | Required Authority |
|---|---|
| Administrative deviation without material risk | TPRM Program Lead within documented delegated authority |
| Low-risk control deviation | Delegated Business Risk Owner and applicable control owner concurrence |
| Medium-risk control deviation | Authorized Business Risk Approver and applicable control owner concurrence |
| High-risk security control deviation | Designated Executive Risk Approver following ERM and Information Security review |
| Critical-risk control deviation | Executive Risk Management Committee within approved exception eligibility |
| Contractual security deviation | Authorized Legal authority and applicable risk approval authority |
| Privacy-related deviation | Privacy and Legal concurrence with applicable risk approval authority |
| AI governance deviation | AI Governance Committee concurrence and applicable risk approval authority |
| Non-waivable legal or regulatory deviation | Not permitted through ordinary exception approval |

Control owner concurrence confirms whether the proposed deviation and compensating controls are technically or operationally acceptable.

It does not independently authorize acceptance of the resulting business risk.

## 16. Remediation Extension Authority

### DOA-023 - Remediation Deadline Governance

The original remediation targets established by the operating standard shall remain traceable.

| Finding Severity | Original Remediation Target | Proposed Extension Approval Authority |
|---|---|---|
| Critical | 15 calendar days | Executive Risk Management Committee |
| High | 30 calendar days | Designated Executive Risk Approver |
| Medium | 90 calendar days | Authorized Business Risk Approver |
| Low | 180 calendar days | Delegated Business Risk Owner |

Extension requests shall include:

- Original finding identifier.
- Original remediation deadline.
- Requested revised deadline.
- Reason remediation cannot be completed on time.
- Current residual risk.
- Business impact.
- Interim compensating controls.
- Updated remediation plan.
- Accountable owner.
- Required review and approval.

Where the extension also constitutes continued acceptance of residual risk, the applicable risk acceptance authority and duration restrictions shall apply.

The stricter applicable approval requirement shall govern.

An extension shall not automatically reduce finding severity or remove the original overdue indicator from historical reporting.

Extensions shall not renew automatically.

## 17. Finding Closure Authority

### DOA-024 - Closure Authorization

| Closure Activity | Responsible Function | Accountable Authority |
|---|---|---|
| Submit corrective action evidence | Vendor or assigned remediation owner | Business Risk Owner for relationship oversight |
| Validate technical remediation | Information Security or qualified independent reviewer | TPRM Program Lead |
| Validate privacy remediation | Privacy Office or qualified reviewer | Authorized Privacy authority |
| Validate contractual remediation | Legal | Authorized Legal authority |
| Validate operational resilience remediation | Business Continuity Management | Authorized BCM authority |
| Authorize assessment finding closure | Authorized reviewer | TPRM Program Lead |
| Validate internal audit finding remediation | Internal Audit | Internal Audit leadership |

Finding closure requires evidence that the relevant corrective action has been completed and validated.

Risk acceptance shall not be recorded as verified remediation.

Where independent validation is required, the corrective action implementer shall not be the sole validator.

## 18. Contractual Security Approval Authority

### DOA-025 - Contractual Decisions

| Decision | Approval Authority |
|---|---|
| Approve standard contractual security language | Authorized Legal authority |
| Approve material contractual deviation | Authorized Legal authority with relevant specialist concurrence |
| Accept residual risk resulting from contractual deviation | Applicable delegated risk approver |
| Approve data processing terms | Authorized Legal and Privacy authorities according to their assigned responsibilities |
| Execute vendor agreement | Authorized organizational contract signatory |
| Approve commercial expenditure | Authorized financial or procurement authority |

Contractual review, contract execution, expenditure approval, residual risk acceptance, and vendor activation are separate decisions.

Completion of one approval does not automatically authorize the others.

Financial expenditure limits shall be governed by the organization's separate corporate financial delegation framework.

This document does not establish financial signing limits.

## 19. Vendor Activation Authority

### DOA-026 - Production Activation

Vendor production activation shall require documented authorization from the applicable Business Owner or designated activation authority after all required governance gates have been satisfied.

Activation authorization requires:

- Valid business ownership.
- Completed or appropriately authorized assessment requirements.
- Documented vendor classification.
- Required due diligence.
- Residual risk evaluation.
- Required risk treatment decisions.
- Applicable contractual authorization.
- Mandatory control gate validation.
- Required independent quality review.
- Valid exceptions where applicable.
- Required specialist authorization.
- Documented activation approval.

### Activation Decision Categories

| Decision | Description |
|---|---|
| Approved | Applicable governance requirements have been satisfied. |
| Approved with Conditions | Activation is permitted within explicitly documented conditions. |
| On Hold | Outstanding requirements prevent activation. |
| Rejected | Engagement is not authorized to proceed. |
| Revoked | Previously granted authorization has been withdrawn. |

### DOA-027 - Conditional Activation

Conditional activation may occur only when:

- The deviation is explicitly eligible for exception.
- Residual risk has been evaluated.
- Required independent reviews are complete.
- Compensating controls are established where necessary.
- Applicable risk acceptance has been approved.
- Activation scope and restrictions are documented.
- Monitoring requirements are established.
- The approval contains an expiration or review date.
- No non-waivable requirement remains unsatisfied.

Conditional activation shall not be used to bypass mandatory regulatory obligations or conceal unresolved material exposure.

## 20. Risk Acceptance and Activation Decision Workflow

```mermaid
flowchart TD
    A[Risk Acceptance Request] --> B[Validate Required Information]
    B --> C{Non-Waivable Requirement Unsatisfied?}
    C -->|Yes| D[Block and Escalate to Legal and Compliance]
    C -->|No| E{Exception Eligible?}
    E -->|No| F[Reject or Require Remediation]
    E -->|Yes| G[Determine Required Approval Authority]
    G --> H[Complete Independent Reviews]
    H --> I{Approver Authorized?}
    I -->|No| J[Reject Approval Attempt]
    I -->|Yes| K{Segregation of Duties Satisfied?}
    K -->|No| L[Reassign or Escalate]
    K -->|Yes| M{Duration Within Limit?}
    M -->|No| N[Return for Revision]
    M -->|Yes| O[Authorized Risk Decision]
    O --> P{Risk Accepted?}
    P -->|No| F
    P -->|Yes| Q[Record Conditions and Expiration]
    Q --> R[Validate All Activation Gates]
    R --> S{All Required Approvals Complete?}
    S -->|No| T[Activation Remains on Hold]
    S -->|Yes| U[Separate Activation Authorization]
```

The workflow illustrates proposed authorization logic and shall not be interpreted as implemented application functionality.

## 21. Periodic Reassessment and Monitoring Authority

### DOA-028 - Reassessment Decisions

| Decision | Proposed Authority |
|---|---|
| Initiate scheduled reassessment | TPRM Operations |
| Initiate event-driven reassessment | TPRM Program Lead |
| Increase assessment frequency | TPRM Program Lead |
| Defer event-driven reassessment | TPRM Program Lead with documented rationale and required specialist concurrence |
| Extend reassessment beyond approved interval | Applicable exception and risk approval authority |
| Close completed reassessment | Authorized TPRM reviewer |
| Approve resulting residual risk | Applicable delegated risk approver |

Reassessment deferrals shall not automatically modify approved regulatory, contractual, or policy deadlines.

Material changes in vendor services shall be evaluated before continued reliance on previous approval decisions.

## 22. Vendor Termination Authority

### DOA-029 - Termination and Offboarding

| Decision | Proposed Authority |
|---|---|
| Initiate planned vendor termination | Accountable Business Owner |
| Authorize contractual termination | Authorized organizational signatory following Legal review |
| Authorize urgent access suspension | Authorized incident response or security authority |
| Approve business transition plan | Accountable Business Owner |
| Validate access revocation | Authorized IAM or IT control owner |
| Validate data disposition | Authorized business, privacy, and technical control owners |
| Authorize final offboarding closure | Accountable Business Owner following required verification |

Emergency security containment may occur under the enterprise incident response procedure without waiting for ordinary TPRM approval.

Emergency action shall be documented and communicated to relevant stakeholders.

## 23. GRC Engineering and Technology Authority

### DOA-030 - Automation Change Governance

| Decision | Approval Authority | Required Review |
|---|---|---|
| Propose risk scoring changes | TPRM Program Lead or ERM | GRC Engineering |
| Approve material risk scoring changes | Executive Risk Management Committee | ERM, Information Security, TPRM Lead |
| Modify approved configuration | Authorized GRC Engineering personnel | Approved change record |
| Validate scoring calculations | Independent business or risk reviewer | ERM and TPRM |
| Approve application access requirements | Authorized Information Security authority | IAM and TPRM |
| Approve privileged application access | Authorized access approver | IAM and Information Security |
| Provision approved access | Authorized IAM administrator | Approved access request |
| Approve technical release | Authorized IT change authority | Security and relevant business reviewers |
| Approve emergency technical changes | Authorized emergency change authority | Subsequent documented review |

GRC Engineering shall not independently:

- Approve business risk acceptance.
- Modify authorized risk thresholds without approval.
- Override mandatory governance gates.
- Grant its own privileged access.
- Approve its own material production changes as sole approver.
- Alter historical approval records without authorized correction procedures.

## 24. Committee Decision Requirements

### DOA-031 - Committee Governance

Committee-based risk decisions shall follow approved committee charters.

The proposed Executive Risk Management Committee membership includes:

- Chief Risk Officer.
- Chief Information Security Officer.
- Chief Information Officer.
- Chief Financial Officer.

Legal, Compliance, Privacy, TPRM, and relevant business representatives shall participate when applicable.

### Proposed Quorum Requirements

- At least three eligible voting members shall participate.
- The CRO or an authorized alternate shall participate.
- The CISO or an authorized alternate shall participate for material cybersecurity risk decisions.
- Conflicted members shall recuse themselves from affected decisions.
- Required Legal and Compliance determinations shall be obtained before decisions involving regulatory eligibility.
- A decision shall require a majority of eligible votes cast.
- A tied decision shall remain unapproved.
- Decisions exceeding committee authority shall be escalated.

If quorum cannot be established after recusals, the committee shall not issue approval.

Committee participation shall not substitute for individual delegated authority where separate authorization is required.

### Required Committee Decision Records

- Committee name.
- Meeting or decision identifier.
- Date and time.
- Participating voting members.
- Applicable recusals.
- Quorum determination.
- Reviewed supporting documentation.
- Risk decision.
- Voting outcome.
- Approval conditions.
- Assigned risk owner.
- Effective date.
- Expiration or review date.
- Escalation requirements.

These are proposed committee operating rules and require reconciliation with formal governance charters.

## 25. Segregation of Duties

### DOA-032 - Authorization Separation

| ID | Requirement |
|---|---|
| DOA-SOD-001 | Required independent reviewers shall not review their own assessment work. |
| DOA-SOD-002 | Material risk acceptance requesters shall not approve their own requests. |
| DOA-SOD-003 | Assessment execution shall not automatically confer risk acceptance authority. |
| DOA-SOD-004 | Corrective action implementers shall not independently validate their own work where independent validation is required. |
| DOA-SOD-005 | GRC engineers shall not independently authorize their own material methodology changes. |
| DOA-SOD-006 | Privileged access requesters shall not independently approve their own access. |
| DOA-SOD-007 | Application administrators shall not use administrative privileges to bypass business approval authority. |
| DOA-SOD-008 | Internal Audit shall remain independent of operational risk ownership. |
| DOA-SOD-009 | Conflicted committee members shall not participate in affected approval votes. |
| DOA-SOD-010 | Required independent approval shall be enforced at the individual identity level. |

Low-risk decisions made by an authorized Business Risk Owner may be permitted within documented limits, provided required assessment review and other applicable segregation controls are satisfied.

Different role assignments held by the same individual do not establish effective separation when individual independence is required.

## 26. Temporary Delegation of Authority

### DOA-033 - Delegation Requirements

Temporary delegation may be established for:

- Planned absence.
- Unplanned absence.
- Organizational transition.
- Temporary operational assignments.
- Business continuity requirements.

Delegation shall be formally documented before use.

### Required Delegation Record

| Field | Requirement |
|---|---|
| Delegation ID | Unique identifier |
| Delegating Authority | Original authorized decision-maker |
| Delegate | Designated authorized individual |
| Business Scope | Applicable business units or relationships |
| Decision Scope | Permitted decision categories |
| Maximum Risk Level | Highest authorized risk exposure |
| Duration Limit | Maximum permitted approval duration |
| Effective Date | Start of delegated authority |
| Expiration Date | End of delegated authority |
| Business Justification | Reason for delegation |
| Approval Record | Evidence of authorized delegation |
| Conflict Review | Applicable segregation and conflict validation |
| Status | Proposed, Active, Expired, Revoked |

### Delegation Restrictions

- Delegation shall not exceed the original authority's approved scope.
- Delegation shall not expand maximum risk approval limits.
- Delegation shall not bypass segregation of duties requirements.
- Delegation shall not authorize non-waivable exceptions.
- Delegation shall not remain active after expiration.
- Subdelegation shall not be permitted unless explicitly authorized.
- Delegation shall be revoked when no longer required.
- Committee approval authority shall not be delegated to a single individual unless expressly permitted by the governing charter.

The expiration of a delegation shall prevent new decisions under that delegation.

Previously valid decisions remain subject to their original scope, conditions, and expiration unless revoked or invalidated.

## 27. Emergency Decision Authority

### DOA-034 - Emergency Governance

Emergency decisions may be required when third-party exposure threatens:

- Critical business operations.
- Restricted information.
- Financial stability.
- Customer service continuity.
- Regulatory obligations.
- Enterprise operational resilience.

Emergency decision-making shall prioritize:

1. Protection of affected systems and information.
2. Containment of identified exposure.
3. Continuity of critical operations.
4. Compliance with applicable obligations.
5. Documented authorization.
6. Timely escalation.
7. Subsequent governance review.

Authorized emergency containment may include access suspension, service restriction, or temporary isolation under the applicable incident response procedure.

Emergency circumstances shall not automatically authorize risk acceptance or vendor activation.

Emergency risk decisions must remain within explicitly established emergency authority.

All emergency decisions shall be documented and submitted for subsequent review.

## 28. Prohibited Approvals

### DOA-035 - Authorization Restrictions

The following decisions shall be prohibited:

- Approval by an individual without valid delegated authority.
- Approval outside assigned business or vendor scope.
- Approval exceeding authorized risk limits.
- Approval exceeding permitted acceptance duration.
- Approval under expired or revoked delegation.
- Approval of non-waivable legal or regulatory violations.
- Material self-approval prohibited by segregation requirements.
- Approval based solely on numerical risk scores.
- Approval based solely on possession of a vendor certification.
- Approval supported by knowingly incomplete or misleading information.
- Approval based on an invalid committee quorum.
- Automatic renewal of expired risk acceptance.
- Backdated approval intended to conceal unauthorized activity.
- Unauthorized modification of historical decisions.
- Production activation without applicable required authorization.

Attempted violations shall be documented, investigated where appropriate, and escalated.

## 29. Approval Record Requirements

### DOA-036 - Decision Documentation

Each approval decision shall maintain the following information.

| Data Element | Description |
|---|---|
| Decision ID | Unique approval identifier |
| Request ID | Associated approval request |
| Vendor ID | Associated third-party identifier |
| Service ID | Associated service relationship |
| Assessment ID | Supporting assessment record |
| Decision Type | Risk acceptance, exception, activation, or other approved category |
| Requester ID | Individual initiating the request |
| Approver ID | Authorized decision-maker or committee reference |
| Approval Authority | Applicable authority level |
| Delegation ID | Supporting delegation where applicable |
| Risk Rating | Relevant residual risk classification |
| Decision | Approved, Rejected, Conditional, Returned, or Revoked |
| Decision Rationale | Documented business and risk justification |
| Conditions | Applicable approval limitations |
| Required Reviews | Supporting specialist and independent reviews |
| Decision Timestamp | Date and time of authorization |
| Effective Date | Start of authorization |
| Expiration Date | End of time-limited authorization where applicable |
| Configuration Version | Applicable authorization rules |
| Evidence References | Supporting documentation |
| Status | Current approval record status |

Material approval records shall remain traceable throughout their lifecycle.

## 30. Approval Status Model

| Status | Description |
|---|---|
| Draft | Request prepared but not submitted |
| Submitted | Request submitted for validation |
| Pending Information | Required documentation remains outstanding |
| Pending Review | Required specialist or independent review in progress |
| Pending Approval | Request awaiting authorized decision |
| Returned | Request requires correction or additional information |
| Approved | Authorization granted |
| Conditionally Approved | Authorization granted subject to documented conditions |
| Rejected | Authorization denied |
| Expired | Approved authorization period has ended |
| Revoked | Previously valid authorization withdrawn |
| Closed | Decision no longer requires active tracking |

Expired, rejected, and revoked decisions shall not be treated as active authorizations.

Historical decisions shall remain available for audit and reporting purposes.

## 31. Approval Revocation and Reassessment

### DOA-037 - Revocation Triggers

An approval shall be reevaluated when:

- Approval conditions are violated.
- Material vendor exposure increases.
- New mandatory control deficiencies are identified.
- Supporting evidence is determined to be inaccurate.
- Compensating controls become ineffective.
- The approved service scope materially changes.
- Applicable regulatory obligations change.
- A significant third-party incident occurs.
- The approved acceptance period expires.
- The original approval is determined to be unauthorized.

Revocation decisions shall include:

- Original approval reference.
- Reason for revocation.
- Effective date.
- Current exposure assessment.
- Required corrective actions.
- Accountable owner.
- Applicable escalation requirements.

A revoked approval shall not be automatically reinstated.

## 32. Proposed Authorization Configuration

The following YAML configuration illustrates the proposed machine-readable authorization baseline.

```yaml
configuration_version: "1.0"
configuration_status: "proposed"

risk_acceptance_authority:
  low:
    authorized_role: delegated_business_risk_owner
    maximum_calendar_days: 365
    required_reviews:
      - documented_assessment

  medium:
    authorized_role: authorized_business_risk_approver
    maximum_calendar_days: 180
    required_reviews:
      - tprm_review

  high:
    authorized_role: designated_executive_risk_approver
    maximum_calendar_days: 90
    required_reviews:
      - enterprise_risk_management
      - information_security

  critical:
    authorized_role: executive_risk_management_committee
    maximum_calendar_days: 30
    required_reviews:
      - enterprise_risk_management
      - ciso_review
      - applicable_specialist_review
      - committee_quorum_validation

remediation_targets_calendar_days:
  critical: 15
  high: 30
  medium: 90
  low: 180

committee_rules:
  minimum_eligible_voting_members: 3
  require_cro_or_authorized_alternate: true
  require_ciso_for_material_cybersecurity_decisions: true
  require_majority_of_votes_cast: true
  allow_tied_vote_approval: false
  require_conflict_recusal: true

delegation_controls:
  require_documented_delegation: true
  require_effective_date: true
  require_expiration_date: true
  allow_authority_expansion: false
  allow_unauthorized_subdelegation: false
  allow_expired_delegation: false

authorization_controls:
  deny_by_default: true
  require_authenticated_identity: true
  require_record_scope_validation: true
  require_valid_delegated_authority: true
  require_independent_reviews: true
  enforce_segregation_of_duties: true
  prohibit_material_self_approval: true
  prohibit_nonwaivable_requirement_override: true
  prohibit_automatic_risk_acceptance: true
  prohibit_automatic_exception_renewal: true
  require_separate_activation_approval: true
  require_material_decision_logging: true
```

The configuration defines proposed authorization requirements.

It does not independently implement authentication, authorization, committee validation, or access control.

Production implementation requires secure server-side enforcement and independent security validation.

## 33. Proposed Authorization Validation Logic

The target authorization engine shall evaluate approval requests using the following sequence.

1. Validate the request and associated record identifiers.
2. Validate authenticated user identity.
3. Confirm the decision type.
4. Confirm applicable business and record scope.
5. Evaluate non-waivable requirements.
6. Confirm exception eligibility where applicable.
7. Identify required approval authority.
8. Validate active delegation where applicable.
9. Validate applicable risk approval limits.
10. Validate requested acceptance duration.
11. Confirm required independent reviews.
12. Evaluate segregation of duties.
13. Validate committee participation where applicable.
14. Validate applicable approval conditions.
15. Permit or deny submission of the approval decision.
16. Record the authorization validation outcome.
17. Require separate activation authorization where applicable.

Successful authorization validation establishes eligibility to record a decision.

It does not automatically determine whether the decision should be approved.

## 34. Authorization Audit Trail

### DOA-038 - Logging Requirements

Material authorization events shall capture:

- Unique event identifier.
- Request identifier.
- Associated vendor and service identifiers.
- Authenticated user identifier.
- Effective organizational role.
- Delegated authority reference.
- Requested action.
- Risk classification.
- Authorization result.
- Approval or rejection rationale.
- Failed authorization checks.
- Event timestamp.
- Applicable configuration version.
- Supporting decision reference.

Audit logging shall include successful and rejected material authorization attempts.

Historical approval records shall not be silently overwritten.

Corrections shall preserve the original record and establish a traceable correction history.

## 35. Proposed Authorization Test Scenarios

| Test ID | Scenario | Expected Result |
|---|---|---|
| DOA-TC-001 | Analyst attempts high-risk acceptance | Authorization denied |
| DOA-TC-002 | Business owner attempts approval outside assigned scope | Authorization denied |
| DOA-TC-003 | Authorized low-risk owner requests approval for 365 days | Eligible if all remaining requirements are satisfied |
| DOA-TC-004 | Medium-risk approver attempts acceptance for 181 days | Authorization denied |
| DOA-TC-005 | High-risk approver requests acceptance for 90 days with required reviews | Eligible for authorized decision |
| DOA-TC-006 | High-risk approval lacks ERM review | Approval blocked |
| DOA-TC-007 | Critical-risk request lacks required committee quorum | Approval blocked |
| DOA-TC-008 | Committee decision results in tied vote | Approval not granted |
| DOA-TC-009 | Conflicted committee member attempts to vote | Vote excluded and quorum reevaluated |
| DOA-TC-010 | Approver attempts non-waivable requirement exception | Authorization denied |
| DOA-TC-011 | Delegate attempts approval after delegation expiration | Authorization denied |
| DOA-TC-012 | Delegate exceeds original approval authority | Authorization denied |
| DOA-TC-013 | Material risk requester attempts self-approval | Authorization denied |
| DOA-TC-014 | Risk acceptance is approved but contractual review remains incomplete | Activation blocked |
| DOA-TC-015 | Approved mandatory control exception has expired | Exception no longer valid |
| DOA-TC-016 | GRC engineer attempts to approve business risk | Authorization denied |
| DOA-TC-017 | System administrator attempts to bypass approval gates | Authorization denied |
| DOA-TC-018 | Assessor attempts required independent review of own work | Authorization denied |
| DOA-TC-019 | Approved risk decision is revoked | Decision no longer treated as active authorization |
| DOA-TC-020 | Vendor criticality remains high after residual risk decreases | Criticality governance remains applicable |
| DOA-TC-021 | Identical valid authorization inputs use the same rule version | Consistent authorization validation result |
| DOA-TC-022 | Risk approval attempt references an unknown role | Authorization denied |
| DOA-TC-023 | User attempts automatic exception renewal | Renewal blocked |
| DOA-TC-024 | Approved conditions are violated | Reevaluation and escalation initiated |
| DOA-TC-025 | Unauthorized approval attempt occurs | Rejection and traceable audit event recorded |

These test scenarios represent proposed acceptance requirements.

Actual test execution results shall be documented during engineering implementation.

## 36. Illustrative Approval Case Study

### Vendor Profile

| Attribute | Details |
|---|---|
| Vendor | Apex Cloud Solutions |
| Vendor ID | VND-000001 |
| Service ID | SVC-000001 |
| Vendor Tier | Critical |
| Inherent Risk | Critical |
| Residual Risk | High |
| Finding ID | FND-000001 |
| Identified Deficiency | Required privileged access MFA is not implemented |
| Mandatory Gate | MCG-004 |
| Requested Risk Acceptance | 60 calendar days |

### Governance Evaluation

- The TPRM Analyst documents the deficiency.
- Information Security evaluates available compensating controls.
- The Business Owner documents the business justification.
- Enterprise Risk Management independently challenges the residual risk assessment.
- Exception eligibility is evaluated against applicable requirements.
- The Designated Executive Risk Approver is identified as the minimum residual risk approval authority.
- Any additional critical-service or control-specific approval requirements are evaluated.
- The requested duration is compared with the 90-day maximum for high residual risk.

### Illustrative Decision

The vendor remains on hold pending completion of required reviews and confirmation that the proposed exception is permissible.

If an eligible exception is authorized, the approval must include documented compensating controls, remediation commitments, monitoring requirements, and an expiration date.

Separate activation authorization must still be obtained.

If the deficiency cannot be permissibly accepted, the organization shall require remediation or reject the proposed engagement.

This case study represents a hypothetical decision scenario rather than an actual approved vendor relationship.

## 37. Performance and Governance Indicators

| Metric ID | Indicator | Proposed Target |
|---|---|---|
| DOA-KPI-001 | Material risk decisions with valid authorized approval | 100% |
| DOA-KPI-002 | Required independent approval reviews completed | 100% |
| DOA-KPI-003 | Time-limited approvals with documented expiration dates | 100% |
| DOA-KPI-004 | Committee decisions with documented quorum validation | 100% |
| DOA-KPI-005 | Temporary delegations with documented scope and expiration | 100% |
| DOA-KRI-001 | Unauthorized material risk approvals | Zero |
| DOA-KRI-002 | Active approvals based on expired or revoked delegation | Zero |
| DOA-KRI-003 | Unauthorized vendor activations | Zero |
| DOA-KRI-004 | Non-waivable requirements overridden | Zero |
| DOA-KRI-005 | Expired exceptions treated as valid authorization | Zero |
| DOA-KCI-001 | Required authorization validation tests passed | 100% before applicable release |

These indicators represent proposed program targets.

Reporting definitions and calculation methodologies shall be established in the Executive Reporting Standard.

## 38. Requirements Traceability

| Governance Component | Related Requirements |
|---|---|
| Business accountability | BR-003, RULE-001 |
| Risk acceptance governance | BR-008, POL-010, STD-023 |
| Maximum acceptance periods | STD-024 |
| Exception management | POL-011, STD-042 |
| Mandatory control gates | STD-016, RULE-006 |
| Vendor classification overrides | STD-008, FR-028 |
| Findings and remediation | STD-019 to STD-022 |
| Approval workflow | FR-054 to FR-059 |
| Contractual approval | POL-012, STD-034 |
| Activation authorization | POL-013, STD-035, RULE-011 |
| Role-based access requirements | SR-001, SR-002 |
| Segregation of duties | SR-004, RACI SOD-001 to SOD-010 |
| Authorized human decisions | SR-012 |
| Automation governance | POL-024, STD-040, STD-041 |
| Auditability | BR-016, NFR-007 |
| Risk approval testing | UAT-007, SOP-TC-008 |
| Independent assurance | GP-008 |

## 39. Monitoring and Periodic Review

The TPRM Program Lead and Enterprise Risk Management shall coordinate periodic review of delegated authority.

Reviews shall evaluate:

- Current organizational roles.
- Validity of delegated authority records.
- Approval scope and risk limits.
- Expired or revoked delegations.
- Unauthorized approval attempts.
- Segregation of duties conflicts.
- Committee membership and quorum requirements.
- Approval workflow effectiveness.
- Changes in applicable obligations.
- Authorization configuration changes.
- Internal audit findings.
- Program maturity and improvement opportunities.

Delegated authority shall be reviewed at least quarterly.

The governing Delegation of Authority document shall be reviewed annually or following material changes.

## 40. Noncompliance and Enforcement

Violations of this document shall be:

- Documented.
- Evaluated for business and security impact.
- Escalated to appropriate management.
- Subject to corrective action.
- Evaluated for potential approval revocation.
- Reviewed for possible access restrictions.
- Considered in program improvement activities.

Unauthorized decisions shall not become valid solely because they have been recorded in an application.

Corrective actions shall follow applicable organizational governance, personnel, legal, and regulatory processes.

## 41. Change Management

Material changes to approval authority shall include:

- Unique change request identifier.
- Description of proposed authority change.
- Business justification.
- Affected roles and responsibilities.
- Affected approval limits.
- Security and regulatory impact.
- Segregation of duties assessment.
- Required governance approval.
- Application configuration impact.
- Testing and validation requirements.
- Implementation date.
- Version history.

Approved changes shall be reconciled with the RACI matrix, stakeholder register, operating standard, procedures, and application authorization configuration.

## 42. Approval and Authorization

| Approval Authority | Status |
|---|---|
| Executive Risk Management Committee | Pending - Simulated |
| Chief Information Security Officer | Pending - Simulated |
| Chief Risk Officer | Pending - Simulated |
| Enterprise Risk Management | Pending - Simulated |
| Legal and Compliance | Pending - Simulated |
| Technology Leadership | Pending - Simulated |
| TPRM Program Lead | Draft Prepared |

## 43. Document Revision History

| Version | Author | Description |
|---|---|---|
| 1.0 | Motunrayo Bamiro | Initial enterprise TPRM Delegation of Authority and authorization design |

---

## Portfolio Disclaimer

This document is part of an independent professional cybersecurity portfolio developed for Nexora Financial Group, a fictional financial services organization.

All approval authorities, risk acceptance limits, committee structures, delegation records, authorization configurations, case studies, and performance targets are proposed and simulated.

The document does not represent an actual corporate delegation framework, implemented authorization engine, regulatory certification, legal advice, or independently validated production security controls.

No confidential employer information, actual approval records, proprietary organizational documentation, or actual third-party assessment records are included.

---

**Developed by Motunrayo Bamiro, CISA**

Cybersecurity Governance | Enterprise Risk Management | TPRM | GRC Engineering | Risk Authorization | Compliance Automation
