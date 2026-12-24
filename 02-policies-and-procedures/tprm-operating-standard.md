# Nexora Financial Group
## Enterprise Third-Party Risk Management Operating Standard

---

## 1. Document Control

| Attribute | Details |
|---|---|
| Document ID | NFG-TPRM-STD-001 |
| Document Title | Enterprise TPRM Operating Standard |
| Organization | Nexora Financial Group |
| Document Owner | Enterprise Risk and Information Security |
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
- [Project Charter](../01-program-governance/project-charter.md)
- [Business Requirements Document](../01-program-governance/business-requirements.md)
- [Governance Operating Model](../01-program-governance/governance-operating-model.md)
- [Stakeholder Register](../01-program-governance/stakeholder-register.md)

## 2. Purpose

This operating standard establishes mandatory and measurable requirements for implementing the Enterprise Third-Party Risk Management Policy.

The standard defines minimum operational requirements for vendor inventory management, risk classification, due diligence, evidence evaluation, security controls, risk treatment, continuous monitoring, reassessment, escalation, quality assurance, and controlled automation.

## 3. Scope

This standard applies to all in-scope third-party relationships across Nexora Financial Group, including technology providers, cloud service providers, software vendors, artificial intelligence service providers, professional services, outsourced business functions, and relevant fourth-party dependencies.

Assessment requirements shall be proportionate to risk exposure, business criticality, service scope, and applicable obligations.

More restrictive applicable legal, regulatory, or contractual requirements shall take precedence.

## 4. Vendor Inventory Requirements

### STD-001 - Mandatory Inventory Fields

Every third-party service relationship shall maintain the following information.

| Data Field | Requirement |
|---|---|
| Vendor ID | Unique vendor identifier |
| Service Relationship ID | Unique identifier for each service relationship |
| Legal Name | Verified vendor legal name |
| Service Description | Documented product or service scope |
| Business Owner | Accountable relationship owner |
| Business Unit | Responsible organizational department |
| Vendor Status | Current lifecycle status |
| Contract Start Date | Required where applicable |
| Contract End Date | Required where applicable |
| Data Classification | Required |
| Business Criticality | Required |
| Inherent Risk Rating | Required following assessment |
| Residual Risk Rating | Required following assessment |
| Vendor Risk Tier | Required following classification |
| Last Assessment Date | Required following assessment |
| Next Reassessment Date | Required for active relationships |
| Open Findings | Linked to remediation records |
| Risk Acceptance | Linked where applicable |
| Fourth-Party Dependencies | Required for material dependencies |

### STD-002 - Inventory Reconciliation

- Vendor records shall be reconciled against procurement, contract, financial, and technology records at least quarterly.
- Critical vendor ownership shall be validated at least quarterly.
- Duplicate vendor records shall be investigated.
- Unidentified active vendors shall be escalated.
- Material inventory discrepancies shall have assigned owners and resolution deadlines.

## 5. Vendor Intake Requirements

### STD-003 - Mandatory Intake Information

Vendor intake shall capture:

- Business justification.
- Vendor and service identification.
- Business relationship owner.
- Intended production implementation date.
- Business processes supported.
- Information classification.
- Estimated data volumes where relevant.
- Personal and regulated information processing.
- Network and system connectivity.
- Privileged access requirements.
- Cloud hosting arrangements.
- Geographic processing locations.
- Artificial intelligence functionality.
- Fourth-party dependencies.
- Business continuity requirements.
- Applicable regulatory exposure.

Incomplete mandatory fields shall prevent standard workflow progression.

Unknown assessment responses shall be documented and resolved or escalated rather than automatically classified as low risk.

## 6. Information Classification

### STD-004 - Data Classification Requirements

| Classification | Description | Illustrative Examples |
|---|---|---|
| Public | Information approved for public disclosure | Public marketing materials |
| Internal | Information intended for internal business use | Internal procedures |
| Confidential | Sensitive business or personal information | Customer information, contracts |
| Restricted | Highly sensitive or regulated information | Credentials, payment data, regulated financial information, PHI where applicable |

The highest applicable information classification shall be considered during vendor risk assessment.

Data classification shall be determined in accordance with the organization's information classification standard.

## 7. Business Criticality

### STD-005 - Criticality Assessment

Vendor criticality shall be evaluated independently of residual cybersecurity risk.

| Factor | Assessment Consideration |
|---|---|
| Operational Dependency | Impact of service interruption |
| Financial Impact | Potential financial loss |
| Customer Impact | Effect on customers and service delivery |
| Regulatory Impact | Potential inability to satisfy obligations |
| Service Substitutability | Availability of alternative providers |
| Recovery Requirements | Required service restoration capabilities |
| Concentration Exposure | Dependency on shared providers or infrastructure |

A third party may be classified as critical when disruption of its services could materially impair a critical business function.

Criticality decisions shall include documented supporting rationale.

## 8. Inherent Risk Assessment

### STD-006 - Inherent Risk Evaluation

Inherent risk shall be evaluated before considering vendor control effectiveness.

Assessment domains shall include, where applicable:

- Information sensitivity.
- Business criticality.
- Technology integration.
- Network and privileged access.
- Regulatory exposure.
- Operational dependency.
- Fourth-party exposure.
- Geographic exposure.
- Financial viability.
- AI-related risks.

The approved Risk Assessment Methodology shall define scoring factors, weights, calculation logic, thresholds, and overrides.

No risk reduction credit shall be applied during inherent risk assessment.

## 9. Vendor Risk Classification

### STD-007 - Vendor Risk Tiers

| Tier | Classification | Assessment Approach |
|---|---|---|
| Tier 1 | Critical | Enhanced due diligence |
| Tier 2 | High | Detailed due diligence |
| Tier 3 | Medium | Standard due diligence |
| Tier 4 | Low | Streamlined due diligence |

Risk tier assignment shall consider inherent risk and criticality.

### STD-008 - Classification Overrides

Classification overrides shall be evaluated when:

- A vendor supports a critical business service.
- Material privileged access is required.
- Highly sensitive information is processed.
- Significant regulatory exposure exists.
- Material concentration risk is identified.
- Critical fourth-party dependencies exist.

Overrides shall require documented justification and authorized review.

Residual risk reductions shall not automatically reduce business criticality.

Numerical scoring thresholds will be finalized in the Risk Assessment Methodology.

## 10. Due Diligence Requirements

### STD-009 - Minimum Due Diligence Matrix

| Assessment Activity | Critical | High | Medium | Low |
|---|---|---|---|---|
| Vendor Intake | Required | Required | Required | Required |
| Inherent Risk Assessment | Required | Required | Required | Required |
| Business Criticality Assessment | Required | Required | Required | Required |
| Security Questionnaire | Enhanced | Detailed | Standard | Streamlined |
| Independent Assurance Evidence | Required | Required | Risk-Based | Risk-Based |
| Security Policy Review | Required | Required | Risk-Based | Risk-Based |
| Penetration Testing Evidence | Required if applicable | Required if applicable | Risk-Based | Risk-Based |
| Vulnerability Management Review | Required | Required | Risk-Based | Risk-Based |
| Business Continuity Review | Required | Required if applicable | Risk-Based | Risk-Based |
| Disaster Recovery Testing Evidence | Required if applicable | Required if applicable | Risk-Based | Risk-Based |
| Privacy Assessment | Where applicable | Where applicable | Where applicable | Where applicable |
| Financial Viability Review | Required | Risk-Based | Risk-Based | Risk-Based |
| Fourth-Party Assessment | Required for material dependencies | Risk-Based | Risk-Based | Risk-Based |
| Contractual Security Review | Required | Required | Required | Proportionate |
| Residual Risk Evaluation | Required | Required | Required | Required |
| Documented Risk Decision | Required | Required | Required | Required |

Required independent assurance may be satisfied through suitable alternative evidence when the assurance mechanism is unavailable or inappropriate to the service.

Alternative evidence shall be evaluated and documented through an authorized review.

## 11. Assessment Questionnaire Standards

### STD-010 - Questionnaire Selection

Assessment personnel shall select questionnaires based on risk exposure and service scope.

Permitted assessment approaches include:

- Standardized Information Gathering questionnaires where appropriately licensed.
- SIG Lite questionnaires where appropriately licensed.
- Organization-developed security questionnaires.
- Cloud security assessment questionnaires.
- AI-specific assessment questionnaires.
- Privacy assessment questionnaires.
- Operational resilience assessment questionnaires.
- Targeted follow-up questionnaires.

Questionnaire responses shall not independently establish control effectiveness without appropriate supporting evidence.

The portfolio shall use original questionnaires and shall not reproduce proprietary or restricted questionnaire content.

## 12. Evidence Quality Standards

### STD-011 - Evidence Evaluation Criteria

| Criterion | Requirement |
|---|---|
| Relevance | Evidence addresses the assessed control and service |
| Scope | Evidence covers applicable systems and environments |
| Validity | Evidence remains current and applicable |
| Reliability | Evidence originates from a credible source |
| Completeness | Evidence provides sufficient information |
| Traceability | Evidence can be linked to the assessment |
| Independence | Independent evidence is preferred where appropriate |

### STD-012 - Evidence Classification

| Evidence Rating | Definition |
|---|---|
| Verified | Sufficient relevant evidence supports the assessment conclusion |
| Partially Verified | Evidence supports only part of the control requirement |
| Unverified | Evidence is missing or insufficient |
| Not Applicable | Control is demonstrably outside the assessed service scope |

Not Applicable determinations shall require documented justification.

Unverified controls shall not receive unsupported effectiveness credit.

## 13. Evidence Currency Requirements

### STD-013 - Proposed Evidence Review Thresholds

| Evidence Type | Proposed Review Requirement |
|---|---|
| SOC 2 Type II Report | Review the latest available report; investigate gaps when the reporting period ended more than 12 months earlier |
| SOC 1 Type II Report | Latest available applicable report aligned with financial reporting assurance needs |
| ISO 27001 Certificate | Verify current validity, scope, and applicable certification information |
| Penetration Test Summary | Generally completed within the preceding 12 months for applicable high and critical services |
| Vulnerability Management Evidence | Current representative evidence, generally within 90 days |
| Disaster Recovery Test Evidence | Generally within 12 months for applicable critical services |
| Security Policies | Current approved versions |
| Security Awareness Evidence | Evidence of the most recent applicable training cycle |
| Incident Response Documentation | Current approved version and relevant testing evidence |
| Security Questionnaire | Completed or reconfirmed during the applicable assessment cycle |

These thresholds are proposed internal requirements, not universal regulatory deadlines.

More recent evidence may be required following material changes, security incidents, or significant identified deficiencies.

Expired or insufficient evidence shall be recorded, evaluated, and escalated where necessary.

## 14. SOC Report Review Requirements

### STD-014 - Independent Assurance Review

SOC reports shall be evaluated for:

- Report type and applicable assurance objectives.
- Independent auditor's opinion.
- Reporting period.
- System description.
- Service and system coverage.
- Control objectives or applicable trust services criteria.
- Control testing results.
- Identified exceptions.
- Complementary User Entity Controls.
- Complementary Subservice Organization Controls where applicable.
- Subservice organization treatment.
- Management responses.
- Subsequent events.
- Reporting period coverage gaps.

Bridge letters or alternative evidence may be requested to evaluate coverage gaps.

A bridge letter shall not be treated as equivalent to an independent assurance report.

SOC report conclusions shall be documented in the applicable assessment record.

## 15. Mandatory Security Control Requirements

### STD-015 - Security Control Baseline

The following requirements shall be evaluated when applicable to the vendor's service and risk exposure.

| Control ID | Control Domain | Minimum Requirement |
|---|---|---|
| CTRL-001 | Security Governance | Documented information security governance responsibilities |
| CTRL-002 | Identity Management | Controlled account provisioning and deprovisioning |
| CTRL-003 | Privileged Access | Restricted and monitored privileged access |
| CTRL-004 | Multifactor Authentication | MFA for applicable privileged and remote access |
| CTRL-005 | Encryption in Transit | Approved secure transmission mechanisms |
| CTRL-006 | Encryption at Rest | Appropriate encryption for sensitive stored information |
| CTRL-007 | Vulnerability Management | Documented identification and remediation processes |
| CTRL-008 | Patch Management | Risk-based security patching |
| CTRL-009 | Incident Response | Documented incident response capability |
| CTRL-010 | Incident Notification | Defined notification obligations |
| CTRL-011 | Security Logging | Appropriate security event logging |
| CTRL-012 | Security Monitoring | Monitoring of relevant security events |
| CTRL-013 | Backup and Recovery | Appropriate backup and restoration capabilities |
| CTRL-014 | Business Continuity | Documented continuity arrangements |
| CTRL-015 | Disaster Recovery | Appropriate recovery capabilities and testing |
| CTRL-016 | Data Protection | Controlled processing and protection of sensitive information |
| CTRL-017 | Secure Development | Appropriate software development security practices |
| CTRL-018 | Application Security | Risk-based application security testing |
| CTRL-019 | Personnel Security | Appropriate personnel security controls |
| CTRL-020 | Security Awareness | Recurring role-appropriate security awareness training |
| CTRL-021 | Change Management | Authorized and controlled production changes |
| CTRL-022 | Subcontractor Security | Governance of material subcontractor risks |
| CTRL-023 | Data Disposition | Secure data return and destruction |
| CTRL-024 | AI Governance | Applicable AI security, privacy, and oversight controls |

Control applicability shall be determined through documented assessment criteria.

## 16. Mandatory Control Gates

### STD-016 - Activation-Blocking Conditions

The following conditions shall trigger formal escalation and prevent standard vendor activation when applicable.

| Gate ID | Condition |
|---|---|
| MCG-001 | Missing accountable business owner |
| MCG-002 | Missing required risk assessment |
| MCG-003 | Unauthorized access to sensitive information |
| MCG-004 | Missing required MFA for privileged access |
| MCG-005 | Inadequate protection of restricted information |
| MCG-006 | Missing applicable incident notification obligations |
| MCG-007 | Unresolved material regulatory noncompliance |
| MCG-008 | Unresolved critical security findings |
| MCG-009 | Missing required resilience capabilities for critical services |
| MCG-010 | Missing authorized risk treatment decision |
| MCG-011 | Unauthorized policy exception |
| MCG-012 | Incomplete required contractual security approval |

Activation may proceed only following documented resolution or an explicitly permitted and authorized exception.

Non-waivable legal or regulatory requirements shall not be bypassed.

Automated risk scores shall not override mandatory control gates.

## 17. Control Effectiveness Assessment

### STD-017 - Control Effectiveness Ratings

| Rating | Definition |
|---|---|
| Effective | Relevant control design and operation are adequately supported |
| Largely Effective | Minor deficiencies exist without materially undermining the control objective |
| Partially Effective | Material weaknesses reduce control effectiveness |
| Ineffective | Control does not adequately address the identified risk |
| Not Implemented | Required control is absent |
| Not Assessed | Evidence or assessment activity is insufficient |
| Not Applicable | Control is demonstrably outside service scope |

Control effectiveness shall consider:

- Design adequacy.
- Implementation status.
- Operating effectiveness.
- Evidence quality.
- Control coverage.
- Relevant control exceptions.
- Compensating controls.

Numerical effectiveness values and calculation rules shall be established in the approved Risk Assessment Methodology.

## 18. Residual Risk Requirements

### STD-018 - Residual Risk Evaluation

Residual risk assessments shall:

- Evaluate individual applicable risk domains.
- Consider inherent risk exposure.
- Evaluate verified control effectiveness.
- Account for material control deficiencies.
- Account for missing or insufficient evidence.
- Evaluate compensating controls.
- Consider mandatory control gate outcomes.
- Document assessment rationale.
- Retain the applicable methodology version.

Residual risk shall not automatically be reduced solely because a vendor possesses a certification or independent assurance report.

## 19. Finding Severity Classification

### STD-019 - Finding Severity Criteria

| Severity | Definition |
|---|---|
| Critical | Immediate or severe exposure that may materially affect critical operations, restricted information, or applicable obligations |
| High | Significant weakness requiring prioritized remediation and management attention |
| Medium | Material but more limited exposure requiring corrective action |
| Low | Minor control weakness or improvement opportunity with limited immediate exposure |

Finding severity shall consider:

- Likelihood.
- Business impact.
- Information sensitivity.
- Service criticality.
- Exploitability.
- Control effectiveness.
- Regulatory exposure.
- Existing compensating controls.

Assessment personnel shall document the rationale supporting severity classifications.

## 20. Remediation Service-Level Requirements

### STD-020 - Remediation Deadlines

| Finding Severity | Proposed Target |
|---|---|
| Critical | 15 calendar days |
| High | 30 calendar days |
| Medium | 90 calendar days |
| Low | 180 calendar days |

Remediation deadlines shall be calculated from the date the finding is formally issued.

Critical findings shall be escalated immediately and shall receive appropriate interim risk treatment.

A remediation deadline does not authorize continued exposure or vendor activation.

Where remediation cannot be completed within the required timeframe, the risk owner shall request an authorized exception before the deadline.

Extensions shall not automatically modify the original target date in historical records.

## 21. Escalation Requirements

### STD-021 - Finding Escalation

| Severity | Initial Escalation Target | Escalation Recipient |
|---|---|---|
| Critical | Immediately, no later than 24 hours after identification | TPRM Lead, Information Security Management, applicable risk authority |
| High | Within 2 business days | TPRM Lead and accountable risk owner |
| Medium | Within 5 business days | Accountable business or finding owner |
| Low | Within 10 business days | Assigned finding owner |

These are proposed internal assessment escalation targets.

Actual security incidents shall follow the enterprise incident response procedure and any applicable shorter notification deadlines.

### STD-022 - Overdue Remediation

Overdue findings shall be:

- Identified through scheduled monitoring.
- Assigned to accountable owners.
- Escalated according to severity.
- Included in appropriate management reporting.
- Subject to revised treatment decisions where necessary.

Critical overdue findings shall receive immediate management review.

## 22. Risk Acceptance Requirements

### STD-023 - Proposed Approval Authority

| Residual Risk | Proposed Approval Authority |
|---|---|
| Low | Delegated Business Risk Owner |
| Medium | Authorized Business Management |
| High | Designated Executive Risk Owner with independent ERM and security review |
| Critical | Executive Risk Management Committee or higher delegated authority |

Formal approval authority shall be established in the Delegation of Authority.

The assessor shall not independently approve material risk acceptance solely because they performed the assessment.

### STD-024 - Proposed Maximum Acceptance Periods

| Residual Risk | Maximum Proposed Period |
|---|---|
| Critical | 30 calendar days |
| High | 90 calendar days |
| Medium | 180 calendar days |
| Low | 365 calendar days |

These periods are proposed maximum limits for documented risk acceptance records.

Shorter periods shall apply where required by exposure, business circumstances, or applicable obligations.

Risk acceptance shall not renew automatically.

Renewal shall require updated assessment information, documented justification, and authorized approval.

Non-waivable regulatory obligations are not eligible for ordinary risk acceptance.

## 23. Continuous Monitoring Requirements

### STD-025 - Monitoring Frequency

| Vendor Tier | Minimum Proposed Monitoring Review |
|---|---|
| Critical | Monthly |
| High | Quarterly |
| Medium | Semiannually |
| Low | Annually |

Event-driven monitoring shall apply to all relevant vendor tiers.

Monitoring activities shall consider:

- External security posture.
- Security incidents.
- Material vulnerabilities.
- Financial viability.
- Assurance report validity.
- Certification validity.
- Significant service changes.
- Subcontractor changes.
- Open security findings.
- Expiring risk acceptances.
- Geographic exposure.
- Concentration risks.
- Operational resilience concerns.

External security ratings shall be investigated as risk indicators rather than treated as conclusive evidence of control failure.

## 24. Periodic Reassessment Requirements

### STD-026 - Reassessment Frequency

| Vendor Tier | Maximum Standard Reassessment Interval |
|---|---|
| Critical | 12 months |
| High | 12 months |
| Medium | 24 months |
| Low | 36 months |

Reassessment due dates shall be calculated from the date the most recent qualifying assessment was finalized.

The applicable approved risk classification shall determine the standard reassessment interval.

More frequent reassessment shall be required when justified by material changes, incidents, regulatory obligations, contractual requirements, or risk exposure.

### STD-027 - Reassessment Notifications

Proposed notification schedule:

- 90 calendar days before the due date.
- 60 calendar days before the due date.
- 30 calendar days before the due date.
- On the due date.
- Upon becoming overdue.

Overdue reassessments shall be escalated in accordance with documented operational procedures.

## 25. Event-Driven Reassessment

### STD-028 - Material Change Triggers

Event-driven reassessment shall be considered when:

- A material security incident occurs.
- A significant control deficiency is identified.
- The vendor materially changes its service scope.
- New sensitive information is processed.
- Privileged access requirements increase.
- A significant subcontractor is introduced.
- Ownership or financial condition materially changes.
- Hosting or processing locations change.
- New AI capabilities are introduced.
- Material regulatory exposure changes.
- Business criticality increases.
- Significant adverse monitoring results are identified.

The TPRM function shall document the decision to perform or defer reassessment, including supporting rationale and applicable approval.

## 26. Third-Party Incident Requirements

### STD-029 - Incident Governance

Third-party incident records shall capture:

- Unique incident identifier.
- Associated vendor and service.
- Date and time identified.
- Incident description.
- Affected systems and information.
- Business impact.
- Incident severity.
- Applicable contractual notification obligations.
- Responsible incident management stakeholders.
- Corrective actions.
- Reassessment decision.
- Current status.

Proposed contractual notification targets for material incidents shall be established through Legal and Information Security review.

Internal notification targets shall not replace applicable contractual or legal reporting requirements.

## 27. Fourth-Party Risk Requirements

### STD-030 - Material Subcontractor Dependencies

Critical and other relevant third-party relationships shall disclose material subcontractor dependencies.

Assessment activities shall evaluate:

- Services performed by the subcontractor.
- Information processed.
- Hosting or processing locations.
- Critical business dependencies.
- Subcontractor security governance.
- Contractual flow-down requirements.
- Incident notification arrangements.
- Business continuity capabilities.
- Exit and transition dependencies.

Material fourth-party dependencies shall be recorded in the vendor inventory.

## 28. Concentration Risk Requirements

### STD-031 - Concentration Assessment

The program shall evaluate concentrations involving:

- Shared cloud infrastructure.
- Common technology providers.
- Geographic regions.
- Critical subcontractors.
- Single-source providers.
- Critical business services.
- Material financial dependencies.

Concentration risk shall be reviewed at least quarterly for material dependencies.

Quantitative thresholds shall be defined through the Concentration Risk Assessment Methodology and approved risk appetite.

Where appropriate, contingency plans and alternative service arrangements shall be evaluated.

## 29. AI Vendor Assessment Requirements

### STD-032 - AI-Specific Due Diligence

AI-enabled third-party services shall be evaluated for applicable risks involving:

- Intended AI use case.
- Model and infrastructure providers.
- Data collection and processing.
- Use of organizational information for model training.
- Data retention and deletion.
- Sensitive information exposure.
- Prompt injection.
- Data leakage.
- Model security testing.
- Access management.
- Human oversight.
- Model reliability.
- Intellectual property.
- Applicable regulatory requirements.
- Material AI system changes.

Production AI use shall remain subject to appropriate security, privacy, legal, and AI governance authorization.

AI-related control deficiencies shall be recorded and treated through established risk management processes.

## 30. Operational Resilience Requirements

### STD-033 - Critical Vendor Resilience

Vendors supporting critical services shall demonstrate appropriate resilience capabilities.

Assessment activities shall evaluate:

- Business continuity plans.
- Disaster recovery plans.
- Recovery testing.
- Recovery time objectives.
- Recovery point objectives.
- Incident communication arrangements.
- Backup and restoration capabilities.
- Service dependencies.
- Alternative service arrangements.
- Exit and transition plans.

Vendor recovery capabilities shall be evaluated against documented business requirements.

Recovery objectives shall be based on business impact analysis rather than universal recovery targets.

## 31. Contractual Security Requirements

### STD-034 - Minimum Contractual Review

Applicable contracts shall be reviewed for:

- Confidentiality requirements.
- Data protection obligations.
- Security control requirements.
- Incident notification.
- Audit and assurance rights.
- Regulatory cooperation.
- Subcontractor obligations.
- Data location restrictions.
- Business continuity requirements.
- Vulnerability remediation obligations.
- Termination assistance.
- Data return or destruction.
- Access revocation.
- Material change notification.

Material deviations shall be documented and reviewed by authorized Legal, security, and business stakeholders.

## 32. Vendor Activation Requirements

### STD-035 - Activation Approval Checklist

Before standard production activation, the following applicable requirements shall be satisfied:

- Vendor record established.
- Business owner assigned.
- Intake completed.
- Inherent risk assessed.
- Vendor tier assigned.
- Required due diligence completed.
- Control deficiencies evaluated.
- Residual risk documented.
- Required risk treatment approved.
- Contractual requirements reviewed.
- Mandatory control gates satisfied.
- Required activation authorization recorded.

Any permitted exception shall be documented before activation.

The application shall distinguish assessment completion from final activation authorization.

## 33. Vendor Offboarding Requirements

### STD-036 - Secure Termination

Offboarding records shall address applicable requirements involving:

- Business authorization.
- Contract termination.
- User account revocation.
- Privileged account revocation.
- API credential revocation.
- Network connectivity removal.
- Application integration termination.
- Organizational data return or destruction.
- Required record retention.
- Outstanding findings.
- Financial and contractual obligations.
- Business transition arrangements.
- Offboarding completion approval.

Access revocation shall be completed according to the approved termination plan and applicable security requirements.

Unresolved offboarding risks shall be documented and escalated.

## 34. Assessment Quality Assurance

### STD-037 - Minimum Quality Review Coverage

| Assessment Category | Proposed Review Coverage |
|---|---|
| Critical Vendor Assessments | 100% independent secondary review |
| High-Risk Vendor Assessments | 100% secondary review |
| Medium-Risk Vendor Assessments | At least 20% risk-based sample |
| Low-Risk Vendor Assessments | At least 10% risk-based sample |
| Mandatory Control Failures | 100% review |
| Material Risk Acceptance Requests | 100% review |

Quality review shall evaluate:

- Assessment completeness.
- Risk classification accuracy.
- Evidence relevance.
- Scoring consistency.
- Control applicability.
- Finding severity.
- Risk treatment decisions.
- Approval authority.
- Record traceability.

Required reviewers shall not review their own assessment work as independent secondary reviewers.

## 35. Records Management

### STD-038 - Required Assessment Records

The program shall retain applicable:

- Vendor intake records.
- Assessment questionnaires.
- Supporting evidence.
- Inherent risk assessments.
- Control effectiveness evaluations.
- Residual risk assessments.
- Findings and remediation records.
- Risk acceptance decisions.
- Contractual reviews.
- Approval records.
- Monitoring records.
- Reassessment records.
- Incident records.
- Offboarding evidence.
- Methodology version history.

Record retention periods shall follow the approved enterprise records retention schedule and applicable obligations.

Legal holds shall suspend ordinary disposal where required.

No confidential production evidence shall be stored in the public portfolio repository.

## 36. Executive Reporting Requirements

### STD-039 - Minimum Reporting Metrics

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

Each metric shall have a documented numerator, denominator where applicable, calculation methodology, reporting frequency, data source, and accountable owner.

Management reporting shall occur monthly.

Material exposures shall be escalated outside routine reporting cycles when required.

## 37. GRC Automation Requirements

### STD-040 - Configurable Business Rules

The proposed application shall support version-controlled configuration of:

- Vendor risk tiers.
- Assessment requirements.
- Reassessment intervals.
- Monitoring intervals.
- Remediation deadlines.
- Risk acceptance expiration limits.
- Mandatory control gates.
- Evidence currency thresholds.
- Notification schedules.
- Escalation conditions.
- Quality review requirements.

### STD-041 - Automation Validation

Automation shall:

- Reject invalid mandatory inputs.
- Produce consistent results for identical valid inputs and methodology versions.
- Preserve historical assessment configurations.
- Identify mandatory control failures.
- Prevent unsupported control effectiveness credit.
- Generate traceable risk recommendations.
- Distinguish recommendations from authorized decisions.
- Record material workflow events.
- Prevent unauthorized approval in the target enterprise implementation.
- Support automated and manual validation testing.

The portfolio prototype shall explicitly identify security and workflow capabilities that have not been implemented.

## 38. Proposed Configuration Baseline

The following configuration illustrates how selected operating requirements may be translated into machine-readable rules.

```yaml
configuration_version: "1.0"
configuration_status: "proposed"

vendor_tiers:
  critical:
    tier: 1
    reassessment_months: 12
    monitoring_review_months: 1
    quality_review_percentage: 100

  high:
    tier: 2
    reassessment_months: 12
    monitoring_review_months: 3
    quality_review_percentage: 100

  medium:
    tier: 3
    reassessment_months: 24
    monitoring_review_months: 6
    quality_review_percentage: 20

  low:
    tier: 4
    reassessment_months: 36
    monitoring_review_months: 12
    quality_review_percentage: 10

remediation_targets_calendar_days:
  critical: 15
  high: 30
  medium: 90
  low: 180

risk_acceptance_max_calendar_days:
  critical: 30
  high: 90
  medium: 180
  low: 365

reassessment_notification_days:
  - 90
  - 60
  - 30
  - 0

governance_controls:
  require_business_owner: true
  require_documented_risk_decision: true
  escalate_mandatory_control_failure: true
  allow_automatic_vendor_approval: false
  allow_automatic_exception_renewal: false
  allow_unsupported_control_credit: false

performance_targets:
  critical_vendor_ownership_percentage: 100
  reassessment_completion_percentage: 95
  authorized_material_risk_acceptance_percentage: 100
  critical_finding_escalation_percentage: 100
```

This configuration is illustrative and has not yet been implemented or tested.

The final configuration schema and validation logic will be developed during GRC engineering implementation.

## 39. Exceptions and Noncompliance

### STD-042 - Standard Exceptions

Exceptions shall:

- Identify the affected requirement.
- Document the associated risk.
- Include a business justification.
- Identify accountable ownership.
- Establish compensating controls where appropriate.
- Receive authorized approval.
- Include a review or expiration date.
- Remain subject to monitoring.
- Be recorded in the exception register.

Expired exceptions shall be reassessed or escalated.

Unauthorized exceptions shall be treated as governance violations.

## 40. Requirements Traceability

| Standard Requirement | Related Policy | Related BRD Requirement |
|---|---|---|
| STD-001 to STD-002 | POL-001 | FR-001 to FR-008 |
| STD-003 to STD-005 | POL-002, POL-003 | FR-009 to FR-021 |
| STD-006 to STD-008 | POL-003, POL-004 | FR-017 to FR-028 |
| STD-009 to STD-014 | POL-005 | FR-029 to FR-040 |
| STD-015 to STD-017 | POL-006 | FR-041, FR-044 |
| STD-018 | POL-007 | FR-041 to FR-046 |
| STD-019 to STD-022 | POL-008, POL-009 | FR-047 to FR-053 |
| STD-023 to STD-024 | POL-010, POL-011 | FR-054 to FR-059 |
| STD-025 to STD-028 | POL-014, POL-015 | FR-060 to FR-071 |
| STD-029 | POL-016 | FR-061, FR-066 |
| STD-030 to STD-031 | POL-017 | BR-014 |
| STD-032 | POL-018 | CR-011 |
| STD-033 | POL-019 | FR-035 |
| STD-034 | POL-012 | FR-072 to FR-077 |
| STD-035 | POL-013 | BR-004, RULE-011 |
| STD-036 | POL-020 | FR-078 to FR-083 |
| STD-037 | POL-022 | BR-005, BR-017 |
| STD-038 | POL-023 | BR-016, NFR-007 |
| STD-039 | POL-025 | RR-001 to RR-014 |
| STD-040 to STD-041 | POL-024 | AR-001 to AR-015 |
| STD-042 | POL-011, POL-027 | BR-008, RULE-008 |

## 41. Standard Review and Maintenance

This standard shall be reviewed:

- At least annually.
- Following material policy changes.
- Following regulatory changes.
- Following significant third-party incidents.
- Following material changes to risk appetite.
- Following significant audit findings.
- Following material methodology changes.
- Following major automation changes.

Changes shall be documented, reviewed, approved, and version controlled.

## 42. Approval and Authorization

| Approval Authority | Status |
|---|---|
| Executive Risk Management Committee | Pending - Simulated |
| Chief Information Security Officer | Pending - Simulated |
| Enterprise Risk Management | Pending - Simulated |
| Legal and Compliance | Pending - Simulated |
| TPRM Program Lead | Draft Prepared |

## 43. Document Revision History

| Version | Author | Description |
|---|---|---|
| 1.0 | Motunrayo Bamiro | Initial enterprise TPRM operating standard |

---

## Portfolio Disclaimer

This operating standard is part of an independent professional cybersecurity portfolio developed for Nexora Financial Group, a fictional financial services organization.

All control requirements, assessment frequencies, remediation deadlines, approval authorities, evidence thresholds, performance targets, and configuration values are proposed for simulation purposes.

These requirements do not represent universal regulatory mandates, actual organizational approvals, completed control implementations, or production-validated automation.

No confidential employer information, proprietary assessment questionnaires, or actual vendor records are included.

---

**Developed by Motunrayo Bamiro, CISA**

Cybersecurity Governance | Third-Party Risk Management | GRC Engineering | Security Assurance | Compliance Automation
