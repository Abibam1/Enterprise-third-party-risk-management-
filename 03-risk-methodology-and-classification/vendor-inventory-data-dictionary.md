# Nexora Financial Group
## Enterprise Vendor Inventory Data Dictionary

---

## 1. Document Control

| Attribute | Details |
|---|---|
| Document ID | NFG-TPRM-DD-001 |
| Document Title | Enterprise Vendor Inventory Data Dictionary |
| Organization | Nexora Financial Group |
| Document Owner | Enterprise Risk and Information Security |
| Process Owner | TPRM Program Lead |
| Author | Motunrayo Bamiro, CISA |
| Executive Sponsor | Chief Information Security Officer |
| Approval Authority | Executive Risk Management Committee |
| Version | 1.0 |
| Status | Proposed - Pending Approval and Validation |
| Review Frequency | Annually or Upon Material Change |
| Classification | Public - Simulated Portfolio |

### Related Documents

- [Project Charter](../01-program-governance/project-charter.md)
- [Business Requirements Document](../01-program-governance/business-requirements.md)
- [Enterprise TPRM Policy](../02-policies-and-procedures/tprm-policy.md)
- [TPRM Operating Standard](../02-policies-and-procedures/tprm-operating-standard.md)
- [TPRM Standard Operating Procedures](../02-policies-and-procedures/tprm-operating-procedures.md)
- [RACI Matrix](../02-policies-and-procedures/raci-matrix.md)
- [Delegation of Authority](../02-policies-and-procedures/delegation-of-authority.md)
- [Risk Acceptance Standard](../02-policies-and-procedures/risk-acceptance-standard.md)
- [Exception Management Procedure](../02-policies-and-procedures/exception-management-procedure.md)
- [Risk Assessment Methodology](risk-assessment-methodology.md)

## 2. Purpose

This data dictionary establishes standardized definitions, data structures, field names, data types, permissible values, validation requirements, ownership responsibilities, and relationships governing the Enterprise Third-Party Risk Management inventory.

The dictionary supports consistent vendor information management, automated risk assessment, reporting, workflow integration, database development, data quality monitoring, and auditability.

It provides the foundation for the proposed CSV datasets, Python application, SQLite database, risk scoring engine, and executive reporting capabilities.

## 3. Objectives

- Establish a centralized third-party inventory.
- Standardize vendor and service relationship records.
- Prevent duplicate records.
- Establish consistent data definitions.
- Maintain accountable business ownership.
- Support risk-based vendor classification.
- Enable automated risk calculations.
- Maintain historical assessment records.
- Support findings and remediation tracking.
- Establish referential integrity requirements.
- Support risk acceptance and exception management.
- Enable reliable executive reporting.
- Establish data validation requirements.
- Support secure application development.

## 4. Enterprise Data Model Principles

| ID | Requirement |
|---|---|
| DD-001 | Every vendor shall have a unique identifier. |
| DD-002 | Every service relationship shall have a unique identifier. |
| DD-003 | Vendor organizations and service relationships shall remain separate entities. |
| DD-004 | Each service relationship shall reference a valid vendor. |
| DD-005 | Active relationships shall have accountable business ownership. |
| DD-006 | Assessment history shall remain traceable. |
| DD-007 | Risk scores shall remain distinguishable from approval decisions. |
| DD-008 | Mandatory control failures shall remain separately recorded. |
| DD-009 | Historical records shall not be silently overwritten. |
| DD-010 | Data definitions shall be consistently applied. |
| DD-011 | Required fields shall be validated before applicable workflow progression. |
| DD-012 | Data access shall follow authorized permissions. |
| DD-013 | Derived data shall retain applicable calculation references. |
| DD-014 | Synthetic portfolio data shall not contain confidential employer information. |
| DD-015 | Unknown information shall not be represented as confirmed low exposure. |

## 5. Data Architecture

The proposed application shall distinguish the following core data entities.

| Entity | Primary Identifier | Purpose |
|---|---|---|
| Vendor | vendor_id | Third-party organization |
| Service Relationship | service_id | Individual business engagement |
| Business Unit | business_unit_id | Organizational ownership |
| User | user_id | Individual system identity |
| Intake Request | intake_id | Proposed service engagement |
| Assessment | assessment_id | Risk assessment record |
| Assessment Response | response_id | Individual assessment response |
| Control Assessment | control_assessment_id | Control evaluation |
| Evidence | evidence_id | Supporting assessment evidence |
| Mandatory Gate Result | gate_result_id | Governance gate evaluation |
| Finding | finding_id | Identified control deficiency |
| Remediation | remediation_id | Corrective action |
| Risk Acceptance | acceptance_id | Authorized risk decision |
| Exception | exception_id | Authorized requirement deviation |
| Approval Decision | decision_id | Documented authorization |
| Monitoring Record | monitoring_id | Ongoing oversight activity |
| Incident | incident_id | Third-party security or operational incident |
| Contract | contract_id | Contractual relationship |
| Fourth-Party Dependency | dependency_id | Subcontractor or shared dependency |
| Offboarding Record | offboarding_id | Termination activities |
| Audit Event | event_id | Historical application activity |
| Delegation | delegation_id | Temporary or permanent delegated authority |

The initial prototype shall progressively implement selected entities.

The full enterprise data architecture represents a target design rather than an implemented database.

## 6. Conceptual Entity Relationship Diagram

```mermaid
erDiagram
    VENDOR ||--o{ SERVICE_RELATIONSHIP : provides
    BUSINESS_UNIT ||--o{ SERVICE_RELATIONSHIP : owns
    USER ||--o{ SERVICE_RELATIONSHIP : manages
    SERVICE_RELATIONSHIP ||--o{ INTAKE_REQUEST : originates
    SERVICE_RELATIONSHIP ||--o{ ASSESSMENT : undergoes
    ASSESSMENT ||--o{ ASSESSMENT_RESPONSE : contains
    ASSESSMENT ||--o{ CONTROL_ASSESSMENT : evaluates
    ASSESSMENT ||--o{ MANDATORY_GATE_RESULT : validates
    ASSESSMENT ||--o{ FINDING : identifies
    FINDING ||--o{ REMEDIATION : requires
    SERVICE_RELATIONSHIP ||--o{ RISK_ACCEPTANCE : has
    SERVICE_RELATIONSHIP ||--o{ EXCEPTION : has
    EXCEPTION ||--o{ EXCEPTION_RISK_ACCEPTANCE : links
    RISK_ACCEPTANCE ||--o{ EXCEPTION_RISK_ACCEPTANCE : supports
    SERVICE_RELATIONSHIP ||--o{ MONITORING_RECORD : monitored_by
    SERVICE_RELATIONSHIP ||--o{ INCIDENT : experiences
    SERVICE_RELATIONSHIP ||--o{ CONTRACT : governed_by
    SERVICE_RELATIONSHIP ||--o{ FOURTH_PARTY_DEPENDENCY : depends_on
    SERVICE_RELATIONSHIP ||--o{ OFFBOARDING_RECORD : terminates_through
```

Evidence and approval decisions may support multiple record types.

Dedicated linking tables shall be used where necessary to preserve referential integrity.

## 7. Data Naming Standards

### DD-016 - Naming Conventions

The proposed application shall use the following conventions:

- Database table names shall use lowercase snake_case.
- Field names shall use lowercase snake_case.
- Record identifiers shall use consistent prefixes.
- Boolean fields shall contain true or false.
- Dates shall use ISO format YYYY-MM-DD.
- Date-time records shall use ISO 8601 format.
- Application audit timestamps shall use UTC.
- Controlled values shall use consistent machine-readable identifiers.
- Human-readable display labels shall remain separate from stored values.
- Empty CSV fields shall represent null where permitted.
- Missing values shall not automatically become zero or false.

### Examples

| Display Label | Stored Field |
|---|---|
| Vendor Name | vendor_name |
| Business Owner | business_owner_id |
| Inherent Risk Score | inherent_risk_score |
| Residual Risk Rating | governed_residual_rating |
| Next Assessment Date | next_assessment_date |
| Mandatory Control Failure | mandatory_gate_failure |

## 8. Standard Data Types

| Data Type | Description | Example |
|---|---|---|
| STRING | Text value | Apex Cloud Solutions |
| INTEGER | Whole number | 25 |
| DECIMAL | Numeric value containing decimal precision | 68.50 |
| BOOLEAN | Logical true or false value | true |
| DATE | Calendar date | 2027-01-15 |
| DATETIME | Date and time | 2027-01-15T14:00:00Z |
| ENUM | Approved controlled value | high |
| JSON | Structured data | Assessment details |
| TEXT | Extended narrative | Business justification |
| FOREIGN KEY | Reference to an associated record | VND-000001 |

The physical database shall map these logical types to appropriate storage types.

Application validation shall enforce permitted ranges and formats.

## 9. Record Identifier Standards

### DD-017 - Unique Identifier Requirements

| Record Type | Prefix | Example |
|---|---|---|
| Vendor | VND | VND-000001 |
| Service Relationship | SVC | SVC-000001 |
| Business Unit | BU | BU-000001 |
| User | USR | USR-000001 |
| Intake | INT | INT-000001 |
| Assessment | ASM | ASM-000001 |
| Assessment Response | RSP | RSP-000001 |
| Control Assessment | CAS | CAS-000001 |
| Evidence | EVD | EVD-000001 |
| Gate Result | GTR | GTR-000001 |
| Finding | FND | FND-000001 |
| Remediation | REM | REM-000001 |
| Risk Acceptance | RA | RA-000001 |
| Exception | EXC | EXC-000001 |
| Approval Decision | DEC | DEC-000001 |
| Monitoring | MON | MON-000001 |
| Incident | INC | INC-000001 |
| Contract | CTR | CTR-000001 |
| Fourth-Party Dependency | DEP | DEP-000001 |
| Offboarding | OFF | OFF-000001 |
| Audit Event | EVT | EVT-000001 |
| Delegation | DLG | DLG-000001 |
| Quality Review | QA | QA-000001 |

Identifiers shall:

- Be unique within their record type.
- Remain stable throughout the record lifecycle.
- Not be reused after termination or archival.
- Not contain confidential information.
- Not depend on the vendor name.
- Be validated before record creation.

Sequential identifiers are proposed for the synthetic prototype.

A production implementation may require an alternative identifier generation mechanism supporting concurrent transactions.

## 10. Vendor Master Data Dictionary

### DD-018 - Vendor Organization Record

Proposed table name: vendors

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| vendor_id | STRING | Yes | Unique vendor identifier |
| vendor_name | STRING | Yes | Registered or recognized vendor name |
| legal_entity_name | STRING | Conditional | Legal contracting entity |
| parent_company_name | STRING | No | Parent organization where applicable |
| vendor_category | ENUM | Yes | Primary vendor classification by service type |
| industry | STRING | Yes | Vendor industry |
| headquarters_country | STRING | Conditional | Country of vendor headquarters |
| website | STRING | No | Official organization website |
| vendor_status | ENUM | Yes | Vendor organization lifecycle status |
| registration_date | DATE | Yes | Inventory registration date |
| created_at | DATETIME | Yes | Record creation timestamp |
| created_by | STRING | Yes | Creating user identifier |
| updated_at | DATETIME | Yes | Latest authorized modification |
| updated_by | STRING | Yes | Modifying user identifier |

### Vendor Category Values

- cloud_service
- software_saas
- payment_processing
- financial_services
- data_processing
- managed_services
- technology_infrastructure
- artificial_intelligence
- professional_services
- healthcare_services
- facilities_services
- telecommunications
- other

Vendor category shall not independently determine inherent risk, criticality, or residual risk.

## 11. Service Relationship Data Dictionary

### DD-019 - Service Relationship Record

Proposed table name: service_relationships

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| service_id | STRING | Yes | Unique service relationship identifier |
| vendor_id | FOREIGN KEY | Yes | Associated vendor organization |
| service_name | STRING | Yes | Name of the provided service |
| service_description | TEXT | Yes | Description of the business service |
| business_unit_id | FOREIGN KEY | Yes | Accountable business unit |
| business_owner_id | FOREIGN KEY | Yes before activation | Accountable relationship owner |
| service_category | ENUM | Yes | Type of service provided |
| relationship_status | ENUM | Yes | Current relationship lifecycle status |
| engagement_date | DATE | Conditional | Start date of the engagement |
| termination_date | DATE | Conditional | Actual termination date |
| data_classification | ENUM | Yes | Highest applicable information classification |
| data_access | BOOLEAN | Yes after intake | Whether organizational data is accessible |
| personal_data_access | BOOLEAN | Yes after intake | Whether personal information is processed |
| restricted_data_access | BOOLEAN | Yes after intake | Whether restricted information is accessible |
| network_access | BOOLEAN | Yes after intake | Whether organizational network access exists |
| privileged_access | BOOLEAN | Yes after intake | Whether privileged access exists |
| cloud_hosted | BOOLEAN | Yes after intake | Whether the service uses cloud infrastructure |
| ai_enabled | BOOLEAN | Yes after intake | Whether the service uses AI capabilities |
| fourth_party_dependency | BOOLEAN | Yes after intake | Whether material subcontractor dependency exists |
| critical_service_dependency | BOOLEAN | Yes after intake | Whether a critical business service depends on the relationship |
| contract_required | BOOLEAN | Yes | Whether formal contractual approval is required |
| current_assessment_id | FOREIGN KEY | Conditional | Current qualifying assessment reference |
| created_at | DATETIME | Yes | Record creation timestamp |
| updated_at | DATETIME | Yes | Latest modification timestamp |

Unknown exposure information shall remain null or otherwise explicitly unresolved during intake.

Mandatory exposure fields shall be resolved before final assessment progression.

## 12. Business Unit Data Dictionary

Proposed table name: business_units

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| business_unit_id | STRING | Yes | Unique business unit identifier |
| business_unit_name | STRING | Yes | Official business unit name |
| executive_owner_id | FOREIGN KEY | Conditional | Accountable executive |
| active | BOOLEAN | Yes | Current organizational status |

### Proposed Business Units

| ID | Business Unit |
|---|---|
| BU-000001 | Information Technology |
| BU-000002 | Information Security |
| BU-000003 | Finance |
| BU-000004 | Enterprise Risk Management |
| BU-000005 | Legal and Compliance |
| BU-000006 | Procurement |
| BU-000007 | Human Resources |
| BU-000008 | Operations |
| BU-000009 | Customer Services |
| BU-000010 | Payment Services |
| BU-000011 | Data and Analytics |
| BU-000012 | Corporate Administration |

## 13. User and Ownership Data Dictionary

Proposed table name: users

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| user_id | STRING | Yes | Unique user identifier |
| display_name | STRING | Yes | User display name |
| business_unit_id | FOREIGN KEY | Yes | Assigned business unit |
| job_role | STRING | Yes | Organizational role |
| account_status | ENUM | Yes | Active, inactive, or suspended |
| created_at | DATETIME | Yes | Record creation timestamp |

Application role assignments and delegated approval authority shall be maintained separately from user profile records.

A job title alone shall not establish risk approval authority.

Actual user authentication credentials shall not be stored in public portfolio datasets.

## 14. Vendor Intake Data Dictionary

Proposed table name: intake_requests

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| intake_id | STRING | Yes | Unique intake identifier |
| service_id | FOREIGN KEY | Yes | Associated proposed service |
| requester_id | FOREIGN KEY | Yes | Requesting individual |
| request_date | DATE | Yes | Submission date |
| business_justification | TEXT | Yes | Reason for proposed engagement |
| proposed_start_date | DATE | Conditional | Intended service commencement |
| expected_service_scope | TEXT | Yes | Proposed service activities |
| intake_status | ENUM | Yes | Current intake workflow status |
| validation_notes | TEXT | Conditional | Outstanding information or validation issues |
| validated_by | FOREIGN KEY | Conditional | Authorized intake validator |
| validation_date | DATETIME | Conditional | Validation completion timestamp |

## 15. Assessment Data Dictionary

### DD-020 - Assessment Record

Proposed table name: assessments

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| assessment_id | STRING | Yes | Unique assessment identifier |
| service_id | FOREIGN KEY | Yes | Assessed service relationship |
| assessment_type | ENUM | Yes | Initial, periodic, or event-driven |
| assessment_status | ENUM | Yes | Current assessment workflow status |
| methodology_version | STRING | Yes | Applied methodology version |
| configuration_version | STRING | Yes | Applied scoring configuration |
| assessor_id | FOREIGN KEY | Yes | Assigned assessor |
| reviewer_id | FOREIGN KEY | Conditional | Required secondary reviewer |
| assessment_start_date | DATE | Yes | Assessment commencement date |
| completion_date | DATE | Conditional | Qualifying assessment completion date |
| inherent_risk_score | DECIMAL | Conditional | Calculated inherent risk score |
| inherent_risk_rating | ENUM | Conditional | Calculated inherent risk rating |
| criticality_score | DECIMAL | Conditional | Calculated business criticality score |
| criticality_rating | ENUM | Conditional | Governed business criticality designation |
| vendor_tier | ENUM | Conditional | Assigned governance tier |
| residual_risk_score | DECIMAL | Conditional | Calculated residual risk score |
| calculated_residual_rating | ENUM | Conditional | Numerical residual risk classification |
| governed_residual_rating | ENUM | Conditional | Residual rating after applicable governance rules |
| assessment_uncertainty | TEXT | Conditional | Unresolved limitations and evidence concerns |
| recommended_treatment | ENUM | Conditional | Proposed risk treatment |
| next_assessment_date | DATE | Conditional | Scheduled reassessment date |
| assessment_conclusion | TEXT | Conditional | Documented final conclusion |

Risk scores shall remain null until valid calculations have been completed.

The absence of a residual risk score shall not establish low residual risk.

## 16. Assessment Response Data Dictionary

Proposed table name: assessment_responses

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| response_id | STRING | Yes | Unique response identifier |
| assessment_id | FOREIGN KEY | Yes | Associated assessment |
| question_id | STRING | Yes | Versioned questionnaire reference |
| domain_id | STRING | Yes | Applicable risk domain |
| response_value | STRING | Conditional | Selected or recorded answer |
| response_score | DECIMAL | Conditional | Approved response-to-score mapping |
| question_weight | DECIMAL | Yes | Applied question weight |
| response_status | ENUM | Yes | Response completeness and applicability |
| applicability_rationale | TEXT | Conditional | Explanation for exclusion |
| supporting_rationale | TEXT | Conditional | Assessment justification |
| recorded_by | FOREIGN KEY | Yes | Recording user |
| recorded_at | DATETIME | Yes | Recording timestamp |

An assessment shall not contain multiple current responses for the same versioned question unless the question explicitly permits multiple selections.

Previous responses shall remain traceable through controlled history.

## 17. Control Assessment Data Dictionary

Proposed table name: control_assessments

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| control_assessment_id | STRING | Yes | Unique control evaluation record |
| assessment_id | FOREIGN KEY | Yes | Associated assessment |
| control_id | STRING | Yes | Applicable control catalog reference |
| control_status | ENUM | Yes | Current control implementation or assessment status |
| design_factor | DECIMAL | Conditional | Design effectiveness factor |
| implementation_factor | DECIMAL | Conditional | Implementation effectiveness factor |
| operating_effectiveness_factor | DECIMAL | Conditional | Operating effectiveness factor |
| evidence_confidence_factor | DECIMAL | Conditional | Evidence reliability factor |
| raw_effectiveness | DECIMAL | Conditional | Calculated unadjusted effectiveness |
| adjusted_effectiveness | DECIMAL | Conditional | Evidence-adjusted effectiveness |
| applicability_rationale | TEXT | Conditional | Justification for non-applicability |
| assessment_notes | TEXT | Conditional | Reviewer evaluation |
| evaluated_by | FOREIGN KEY | Conditional | Authorized control evaluator |
| evaluation_date | DATETIME | Conditional | Evaluation timestamp |

Control factors shall remain within the range of zero to one.

Unimplemented controls shall receive zero effectiveness credit.

Permitted exceptions shall not be recorded as successful control implementation.

## 18. Evidence Data Dictionary

Proposed table name: evidence_records

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| evidence_id | STRING | Yes | Unique evidence identifier |
| service_id | FOREIGN KEY | Yes | Associated service relationship |
| evidence_type | ENUM | Yes | Category of supporting evidence |
| evidence_title | STRING | Yes | Evidence description |
| evidence_reference | STRING | Yes | Authorized storage reference |
| evidence_date | DATE | Conditional | Date evidence was issued |
| coverage_start_date | DATE | Conditional | Start of evidence coverage |
| coverage_end_date | DATE | Conditional | End of evidence coverage |
| review_date | DATE | Conditional | Evidence review date |
| reviewed_by | FOREIGN KEY | Conditional | Reviewing individual |
| evidence_confidence | ENUM | Conditional | Evaluated confidence level |
| evidence_status | ENUM | Yes | Pending, reviewed, accepted, rejected, or expired |
| confidentiality_classification | ENUM | Yes | Evidence sensitivity |

### Evidence Types

- soc1_report
- soc2_report
- iso_certificate
- security_questionnaire
- penetration_test_summary
- security_policy
- business_continuity_plan
- disaster_recovery_test
- vulnerability_assessment
- access_control_evidence
- contractual_document
- alternative_assurance
- other

The public portfolio shall contain fictional evidence references only.

Actual vendor assurance reports and confidential security documentation shall not be published.

## 19. Mandatory Control Gate Data Dictionary

Proposed table name: mandatory_gate_results

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| gate_result_id | STRING | Yes | Unique gate evaluation record |
| service_id | FOREIGN KEY | Yes | Associated service relationship |
| assessment_id | FOREIGN KEY | Conditional | Supporting assessment |
| gate_id | STRING | Yes | Mandatory gate reference |
| gate_status | ENUM | Yes | Current gate outcome |
| exception_id | FOREIGN KEY | Conditional | Linked permissible exception |
| blocking | BOOLEAN | Yes | Whether progression is prevented |
| rationale | TEXT | Yes | Basis for the gate outcome |
| evaluated_by | FOREIGN KEY | Conditional | Evaluating individual |
| evaluated_at | DATETIME | Yes | Evaluation timestamp |

### Permitted Gate Status Values

- satisfied
- failed
- pending
- not_applicable
- permitted_exception_authorized

A permitted exception shall satisfy a gate only when its authorization is effective, properly scoped, and eligible under governing requirements.

Historical control deficiencies shall remain visible.

## 20. Findings Data Dictionary

Proposed table name: findings

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| finding_id | STRING | Yes | Unique finding identifier |
| assessment_id | FOREIGN KEY | Yes | Originating assessment |
| service_id | FOREIGN KEY | Yes | Affected relationship |
| control_id | STRING | Conditional | Associated control |
| finding_title | STRING | Yes | Summary of deficiency |
| finding_description | TEXT | Yes | Detailed deficiency |
| severity | ENUM | Yes | Finding severity |
| identified_date | DATE | Yes | Initial identification date |
| issued_date | DATE | Yes | Formal finding issuance date |
| original_due_date | DATE | Yes | Original remediation deadline |
| current_due_date | DATE | Yes | Current authorized remediation deadline |
| remediation_owner_id | FOREIGN KEY | Yes | Accountable internal remediation owner |
| finding_status | ENUM | Yes | Current finding status |
| escalation_status | ENUM | Yes | Current escalation state |
| closure_date | DATE | Conditional | Verified finding closure date |
| closure_evidence_id | FOREIGN KEY | Conditional | Supporting remediation evidence |
| closed_by | FOREIGN KEY | Conditional | Authorized closure reviewer |

The original remediation deadline shall remain unchanged when an authorized extension is recorded.

Risk acceptance shall not constitute verified finding closure.

## 21. Remediation Data Dictionary

Proposed table name: remediation_records

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| remediation_id | STRING | Yes | Unique corrective action identifier |
| finding_id | FOREIGN KEY | Yes | Associated finding |
| action_description | TEXT | Yes | Proposed corrective action |
| action_owner_id | FOREIGN KEY | Yes | Accountable internal owner |
| original_target_date | DATE | Yes | Initial corrective action target |
| current_target_date | DATE | Yes | Authorized current target |
| remediation_status | ENUM | Yes | Current corrective action status |
| progress_percentage | INTEGER | Conditional | Reported completion percentage |
| extension_decision_id | FOREIGN KEY | Conditional | Authorized deadline extension |
| completion_date | DATE | Conditional | Reported completion date |
| validation_date | DATE | Conditional | Independent validation date |
| validated_by | FOREIGN KEY | Conditional | Authorized validator |

Progress percentage shall remain between zero and 100.

Reported completion shall not automatically establish verified remediation.

## 22. Risk Acceptance Data Dictionary

Proposed table name: risk_acceptances

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| acceptance_id | STRING | Yes | Unique risk acceptance identifier |
| service_id | FOREIGN KEY | Yes | Associated service relationship |
| assessment_id | FOREIGN KEY | Yes | Supporting risk assessment |
| predecessor_acceptance_id | FOREIGN KEY | Conditional | Previous acceptance where renewed |
| risk_owner_id | FOREIGN KEY | Yes | Accountable risk owner |
| requester_id | FOREIGN KEY | Yes | Request initiator |
| risk_description | TEXT | Yes | Identified residual exposure |
| residual_risk_rating | ENUM | Yes | Risk rating at decision |
| business_justification | TEXT | Yes | Acceptance rationale |
| requested_duration_days | INTEGER | Yes | Requested authorization duration |
| effective_date | DATE | Conditional | Authorization commencement |
| expiration_date | DATE | Conditional | First invalid authorization date |
| approval_decision_id | FOREIGN KEY | Conditional | Authorized decision |
| approval_conditions | TEXT | Conditional | Applicable conditions |
| monitoring_plan | TEXT | Yes | Ongoing monitoring requirements |
| renewal_count | INTEGER | Yes | Number of prior approved renewals |
| workflow_status | ENUM | Yes | Request lifecycle status |
| authorization_state | ENUM | Yes | Current authorization validity |

Risk acceptance records shall preserve the risk rating applicable to the original decision.

Subsequent risk reassessment results shall remain separately traceable.

## 23. Exception Data Dictionary

Proposed table name: exceptions

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| exception_id | STRING | Yes | Unique exception identifier |
| service_id | FOREIGN KEY | Yes | Associated service relationship |
| assessment_id | FOREIGN KEY | Conditional | Supporting assessment |
| predecessor_exception_id | FOREIGN KEY | Conditional | Previous exception where renewed |
| requirement_id | STRING | Yes | Affected requirement |
| control_id | STRING | Conditional | Associated control |
| gate_id | STRING | Conditional | Associated mandatory gate |
| exception_category | ENUM | Yes | Type of deviation |
| exception_owner_id | FOREIGN KEY | Yes | Accountable exception owner |
| requester_id | FOREIGN KEY | Yes | Initiating individual |
| exception_description | TEXT | Yes | Requested deviation |
| business_justification | TEXT | Yes | Supporting rationale |
| materiality | ENUM | Yes | Exception significance |
| residual_risk_rating | ENUM | Yes | Associated residual exposure |
| affected_scope | TEXT | Yes | Authorized service and technical scope |
| eligibility_confirmed | BOOLEAN | Conditional | Explicit exception eligibility |
| requested_duration_days | INTEGER | Yes | Requested authorization period |
| effective_date | DATE | Conditional | Authorization commencement |
| expiration_date | DATE | Conditional | First invalid authorization date |
| approval_decision_id | FOREIGN KEY | Conditional | Authorized exception decision |
| monitoring_plan | TEXT | Yes | Ongoing oversight requirements |
| renewal_count | INTEGER | Yes | Number of previous approved renewals |
| workflow_status | ENUM | Yes | Request lifecycle status |
| authorization_state | ENUM | Yes | Current authorization validity |

Related findings and required risk acceptances shall be connected through dedicated linking records.

Exceptions shall not automatically renew.

## 24. Approval Decision Data Dictionary

Proposed table name: approval_decisions

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| decision_id | STRING | Yes | Unique approval decision |
| service_id | FOREIGN KEY | Conditional | Associated relationship |
| decision_type | ENUM | Yes | Type of governance decision |
| approver_id | FOREIGN KEY | Conditional | Authorized individual |
| committee_reference | STRING | Conditional | Authorized committee decision reference |
| delegation_id | FOREIGN KEY | Conditional | Applicable delegated authority |
| decision | ENUM | Yes | Recorded decision outcome |
| decision_rationale | TEXT | Yes | Supporting justification |
| decision_timestamp | DATETIME | Yes | Authorization timestamp |
| effective_date | DATE | Conditional | Authorization commencement |
| expiration_date | DATE | Conditional | Authorization expiration |
| conditions | TEXT | Conditional | Approval conditions |
| configuration_version | STRING | Yes | Applicable authorization rule version |

Each decision shall identify an authorized individual or governance body.

Decision references shall be connected to their specific request through validated relationships.

## 25. Monitoring Data Dictionary

Proposed table name: monitoring_records

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| monitoring_id | STRING | Yes | Unique monitoring identifier |
| service_id | FOREIGN KEY | Yes | Monitored relationship |
| monitoring_type | ENUM | Yes | Category of monitoring activity |
| scheduled_date | DATE | Conditional | Planned monitoring date |
| completed_date | DATE | Conditional | Actual completion date |
| monitoring_status | ENUM | Yes | Scheduled, completed, overdue, or cancelled |
| identified_change | BOOLEAN | Conditional | Whether material change was identified |
| escalation_required | BOOLEAN | Conditional | Whether escalation is required |
| monitoring_notes | TEXT | Conditional | Monitoring outcome |
| reviewed_by | FOREIGN KEY | Conditional | Reviewing individual |

Monitoring records shall preserve historical review outcomes and original scheduled dates.

## 26. Third-Party Incident Data Dictionary

Proposed table name: incidents

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| incident_id | STRING | Yes | Unique incident identifier |
| service_id | FOREIGN KEY | Yes | Affected service relationship |
| incident_type | ENUM | Yes | Security or operational incident category |
| incident_description | TEXT | Yes | Summary of incident |
| severity | ENUM | Yes | Evaluated incident severity |
| identified_at | DATETIME | Yes | Identification timestamp |
| notified_at | DATETIME | Conditional | Notification timestamp |
| business_impact | TEXT | Conditional | Assessed business consequences |
| incident_status | ENUM | Yes | Current incident status |
| reassessment_required | BOOLEAN | Conditional | Event-driven reassessment requirement |
| closure_date | DATE | Conditional | Authorized incident closure |

A single incident affecting multiple service relationships shall be supported through linking records during database development.

## 27. Contract Data Dictionary

Proposed table name: contracts

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| contract_id | STRING | Yes | Unique contractual record |
| service_id | FOREIGN KEY | Yes | Associated service relationship |
| contract_reference | STRING | Yes | Authorized contract reference |
| contract_status | ENUM | Yes | Current contract lifecycle status |
| effective_date | DATE | Conditional | Contract commencement |
| expiration_date | DATE | Conditional | Contract expiration |
| legal_review_status | ENUM | Yes | Contractual review outcome |
| security_review_status | ENUM | Yes | Security provision review outcome |
| incident_notification_required | BOOLEAN | Conditional | Applicable notification requirement |
| audit_rights_reviewed | BOOLEAN | Conditional | Review of applicable audit rights |
| data_protection_reviewed | BOOLEAN | Conditional | Review of applicable protection terms |
| contract_owner_id | FOREIGN KEY | Yes | Accountable internal contract owner |

Contractual review and risk acceptance shall remain distinct decisions.

## 28. Fourth-Party Dependency Data Dictionary

Proposed table name: fourth_party_dependencies

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| dependency_id | STRING | Yes | Unique dependency identifier |
| service_id | FOREIGN KEY | Yes | Dependent service relationship |
| fourth_party_name | STRING | Yes | Identified subcontractor or dependency |
| dependency_type | ENUM | Yes | Nature of dependency |
| material_dependency | BOOLEAN | Yes | Whether dependency is material |
| data_access | BOOLEAN | Conditional | Whether organizational data is accessible |
| country | STRING | Conditional | Relevant processing or operating country |
| concentration_group | STRING | Conditional | Shared dependency classification |
| review_status | ENUM | Yes | Current dependency review status |

Fourth-party relationships shall support enterprise concentration risk evaluation.

## 29. Offboarding Data Dictionary

Proposed table name: offboarding_records

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| offboarding_id | STRING | Yes | Unique offboarding record |
| service_id | FOREIGN KEY | Yes | Terminating relationship |
| termination_reason | TEXT | Yes | Reason for termination |
| initiated_date | DATE | Yes | Offboarding initiation date |
| target_completion_date | DATE | Yes | Planned completion date |
| access_revoked | BOOLEAN | Conditional | Verified access revocation |
| data_disposition_verified | BOOLEAN | Conditional | Verified data return or destruction |
| contractual_obligations_reviewed | BOOLEAN | Conditional | Applicable contractual review |
| outstanding_risks_reviewed | BOOLEAN | Conditional | Remaining exposure evaluation |
| offboarding_status | ENUM | Yes | Current termination workflow state |
| closure_decision_id | FOREIGN KEY | Conditional | Authorized closure decision |
| completion_date | DATE | Conditional | Verified offboarding completion |

Non-applicable offboarding activities shall require documented rationale.

Relationship termination shall not automatically delete historical records.

## 30. Audit Event Data Dictionary

Proposed table name: audit_events

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| event_id | STRING | Yes | Unique audit event identifier |
| actor_id | STRING | Yes | Authenticated user or identified system process |
| event_type | ENUM | Yes | Recorded activity category |
| record_type | STRING | Yes | Affected entity type |
| record_id | STRING | Yes | Affected record identifier |
| event_timestamp | DATETIME | Yes | Event occurrence in UTC |
| previous_value | JSON | Conditional | Relevant previous record state |
| new_value | JSON | Conditional | Relevant updated record state |
| event_outcome | ENUM | Yes | Successful, denied, or failed |
| event_rationale | TEXT | Conditional | Supporting decision rationale |
| configuration_version | STRING | Conditional | Applicable rule version |

Audit events shall record authorized and rejected material operations.

Sensitive values and authentication secrets shall not be written into audit logs.

Production-grade tamper resistance is outside the initial prototype scope.

## 31. Delegation Data Dictionary

Proposed table name: delegations

| Field Name | Data Type | Required | Description |
|---|---|---|---|
| delegation_id | STRING | Yes | Unique delegation reference |
| delegating_authority_id | FOREIGN KEY | Yes | Original authorized authority |
| delegate_id | FOREIGN KEY | Yes | Authorized delegate |
| decision_scope | TEXT | Yes | Permitted decision categories |
| business_scope | TEXT | Yes | Authorized organizational scope |
| maximum_risk_level | ENUM | Conditional | Highest permitted risk level |
| maximum_duration_days | INTEGER | Conditional | Permitted acceptance duration |
| effective_date | DATE | Yes | Delegation commencement |
| expiration_date | DATE | Yes | Delegation expiration |
| delegation_status | ENUM | Yes | Proposed, active, expired, or revoked |
| authorization_reference | STRING | Yes | Supporting delegation evidence |

Delegation shall not exceed the original authority's approved limits.

## 32. Controlled Value Catalog

### DD-021 - Risk Rating Values

| Stored Value | Display Label | Relative Rank |
|---|---|---:|
| low | Low | 1 |
| medium | Medium | 2 |
| high | High | 3 |
| critical | Critical | 4 |

Risk ratings, finding severity, and vendor tiers may use the same labels but represent different governance dimensions.

### Information Classification Values

| Stored Value | Description |
|---|---|
| public | Information authorized for public disclosure |
| internal | Information intended for internal organizational use |
| confidential | Sensitive information requiring controlled access |
| restricted | Highly sensitive information requiring enhanced protection |

These are proposed information classification labels.

They shall be reconciled with the TPRM Operating Standard before implementation.

### Assessment Type Values

- initial
- periodic
- event_driven

### Risk Treatment Values

- mitigate
- avoid
- transfer
- accept

### Response Status Values

- answered
- not_applicable
- unknown
- not_assessed
- pending_evidence

### Control Status Values

- implemented
- partially_implemented
- not_implemented
- unverified
- not_assessed
- not_applicable

Exception authorization shall be stored separately from control implementation status.

### Authorization State Values

- not_authorized
- not_yet_effective
- effective
- suspended
- expired
- revoked
- superseded
- closed

Authorization validity shall be evaluated from underlying decisions, dates, conditions, scope, and revocation records.

It shall not rely exclusively on a manually entered status.

## 33. Lifecycle Status Standards

### DD-022 - Service Relationship Lifecycle

Proposed relationship status values:

- draft
- proposed
- on_hold
- approved_for_activation
- active
- rejected
- pending_termination
- terminated

Detailed intake and assessment workflow states shall be recorded separately.

An active relationship may undergo reassessment without losing its active service status.

### Assessment Workflow Status Values

- draft
- submitted
- pending_information
- inherent_risk_assessment
- classified
- due_diligence
- control_evaluation
- residual_risk_assessment
- pending_review
- pending_remediation
- pending_risk_decision
- on_hold
- completed
- cancelled

### Risk Acceptance and Exception Workflow Values

- draft
- submitted
- pending_information
- under_review
- pending_specialist_review
- pending_risk_acceptance
- pending_approval
- returned
- approved
- conditionally_approved
- rejected
- renewal_pending
- closed

Pending risk acceptance applies only where a separate linked risk decision is required.

Effective authorization state shall remain separate from request workflow status.

The complete status catalog shall be reconciled with the Standard Operating Procedures, Risk Acceptance Standard, and Exception Management Procedure before database implementation.

## 34. Risk Domain Identifier Catalog

| Domain ID | Stored Domain Name | Proposed Weight |
|---|---|---:|
| RD-001 | cybersecurity | 20 |
| RD-002 | data_privacy | 15 |
| RD-003 | operational | 10 |
| RD-004 | regulatory_compliance | 10 |
| RD-005 | information_technology | 10 |
| RD-006 | business_continuity | 10 |
| RD-007 | financial | 5 |
| RD-008 | contractual | 5 |
| RD-009 | fourth_party | 5 |
| RD-010 | concentration | 4 |
| RD-011 | artificial_intelligence | 3 |
| RD-012 | reputational | 3 |
| Total | | 100 |

The controlled risk scoring configuration shall serve as the authoritative source for executable domain weights.

The dictionary shall not be used as an independently maintained calculation configuration.

## 35. Derived Fields and Calculation Ownership

### DD-023 - Calculated Data

| Derived Field | Calculation or Source |
|---|---|
| inherent_risk_score | Weighted normalized inherent risk calculation |
| inherent_risk_rating | Approved risk classification thresholds |
| criticality_score | Weighted business criticality calculation |
| criticality_rating | Calculated rating and mandatory criticality designation |
| vendor_tier | Higher applicable inherent and criticality rating, with authorized overrides |
| raw_effectiveness | Weighted control dimension calculation |
| adjusted_effectiveness | Raw effectiveness adjusted for evidence confidence |
| residual_risk_score | Weighted domain-level residual risk calculation |
| governed_residual_rating | Calculated residual rating and applicable governance floors or overrides |
| original_due_date | Finding issuance date plus applicable remediation period |
| next_assessment_date | Qualifying assessment completion date plus required calendar interval |
| expiration_date | Authorized effective date plus approved calendar-day duration |
| authorization_state | Validity evaluation of decisions, dates, conditions, and scope |
| mandatory_gate_failure | Derived from unresolved applicable blocking gate outcomes |

Derived fields shall not be treated as freely editable user inputs.

Where an authorized override is permitted, the original calculated value, override rationale, decision reference, and approving authority shall remain traceable.

## 36. Monitoring and Reassessment Configuration

| Vendor Tier | Monitoring Frequency | Reassessment Interval |
|---|---|---|
| critical | Monthly | 12 calendar months |
| high | Quarterly | 12 calendar months |
| medium | Semiannually | 24 calendar months |
| low | Annually | 36 calendar months |

All vendor tiers remain subject to event-driven reassessment.

Reassessment dates shall be calculated from the qualifying assessment completion date.

Calendar-month calculations shall account for dates falling beyond the final day of the destination month.

The original schedule shall remain traceable when authorized deferrals occur.

## 37. Finding Remediation Configuration

| Finding Severity | Target Calendar Days |
|---|---:|
| critical | 15 |
| high | 30 |
| medium | 90 |
| low | 180 |

Original remediation targets shall be calculated from the formal finding issuance date.

Escalation deadlines and remediation deadlines shall remain separate.

Risk acceptance shall not automatically extend remediation deadlines.

Authorized extensions shall preserve original target dates.

## 38. Risk Acceptance Duration Configuration

| Governed Residual Risk | Maximum Calendar Days |
|---|---:|
| low | 365 |
| medium | 180 |
| high | 90 |
| critical | 30 |

Duration limits shall follow the Delegation of Authority and Risk Acceptance Standard.

An authorization shall be effective on or after its approved effective date and before its expiration date, subject to all other validity requirements.

The final application shall consume these values from a controlled authoritative configuration source.

## 39. Initial Synthetic Inventory Dataset

### DD-024 - Pilot Dataset Structure

The initial dataset shall contain 25 fictional third-party service relationships.

The dataset shall use a simplified flat CSV structure combining selected vendor and relationship attributes.

The flat inventory is an import and analysis format.

It does not replace the normalized relational database design.

### Required CSV Columns

| Column Name | Data Type | Required |
|---|---|---|
| vendor_id | STRING | Yes |
| vendor_name | STRING | Yes |
| service_id | STRING | Yes |
| service_name | STRING | Yes |
| service_description | TEXT | Yes |
| vendor_category | ENUM | Yes |
| business_unit_id | STRING | Yes |
| business_unit_name | STRING | Yes |
| business_owner_id | STRING | Yes |
| relationship_status | ENUM | Yes |
| data_classification | ENUM | Yes |
| data_access | BOOLEAN | Yes |
| personal_data_access | BOOLEAN | Yes |
| restricted_data_access | BOOLEAN | Yes |
| network_access | BOOLEAN | Yes |
| privileged_access | BOOLEAN | Yes |
| cloud_hosted | BOOLEAN | Yes |
| ai_enabled | BOOLEAN | Yes |
| fourth_party_dependency | BOOLEAN | Yes |
| critical_service_dependency | BOOLEAN | Yes |
| contract_required | BOOLEAN | Yes |
| registration_date | DATE | Yes |
| engagement_date | DATE | Conditional |
| expected_vendor_tier | ENUM | Yes |

### Dataset Rules

- Every row shall represent one service relationship.
- service_id shall be unique across the dataset.
- vendor_id may repeat when one vendor provides multiple services.
- Repeated vendor identifiers shall retain consistent vendor master information.
- All vendor names and owner identifiers shall be fictional.
- Boolean values shall use lowercase true or false.
- Date values shall use YYYY-MM-DD format.
- Unavailable optional dates shall remain empty.
- Expected vendor tiers shall be used for synthetic scenario validation.
- Expected vendor tiers shall not be treated as calculated assessment results.
- Risk calculations shall use assessment inputs and approved scoring configuration.
- The initial CSV shall not contain fabricated completed assessment scores.

## 40. Illustrative Synthetic Inventory Record

| Field | Example Value |
|---|---|
| vendor_id | VND-000001 |
| vendor_name | Apex Cloud Solutions |
| service_id | SVC-000001 |
| service_name | Enterprise Cloud Hosting |
| service_description | Cloud infrastructure supporting financial operations |
| vendor_category | cloud_service |
| business_unit_id | BU-000001 |
| business_unit_name | Information Technology |
| business_owner_id | USR-000001 |
| relationship_status | on_hold |
| data_classification | restricted |
| data_access | true |
| personal_data_access | true |
| restricted_data_access | true |
| network_access | true |
| privileged_access | true |
| cloud_hosted | true |
| ai_enabled | false |
| fourth_party_dependency | true |
| critical_service_dependency | true |
| contract_required | true |
| registration_date | 2026-12-28 |
| engagement_date | null |
| expected_vendor_tier | critical |

This example preserves the fictional Apex Cloud Solutions scenario established in the preceding governance documents.

The service remains on hold pending assessment and applicable authorization.

## 41. Pilot Dataset Coverage

| Expected Vendor Tier | Planned Service Relationships |
|---|---:|
| Critical | 5 |
| High | 8 |
| Medium | 7 |
| Low | 5 |
| Total | 25 |

The distribution represents a scenario design target.

The calculated vendor tiers shall be determined by the risk scoring engine.

Discrepancies between expected and calculated results shall be investigated rather than manually concealed.

## 42. Data Validation Rules

### DD-025 - Validation Requirements

| Validation ID | Rule |
|---|---|
| DVAL-001 | vendor_id shall follow the approved identifier format. |
| DVAL-002 | service_id shall follow the approved identifier format. |
| DVAL-003 | service_id shall be unique. |
| DVAL-004 | Required vendor names shall not be empty. |
| DVAL-005 | Required service names shall not be empty. |
| DVAL-006 | Required business ownership shall be established. |
| DVAL-007 | Business unit identifiers shall reference valid business units. |
| DVAL-008 | Boolean fields shall contain permitted Boolean values. |
| DVAL-009 | Dates shall follow the approved date format. |
| DVAL-010 | Enumeration fields shall contain approved values. |
| DVAL-011 | Risk scores shall remain between 0 and 100. |
| DVAL-012 | Control effectiveness factors shall remain between 0 and 1. |
| DVAL-013 | Required risk responses shall not be silently defaulted. |
| DVAL-014 | Expiration dates shall follow valid effective dates. |
| DVAL-015 | Active relationships shall satisfy applicable ownership requirements. |
| DVAL-016 | Terminated relationships shall contain required termination information. |
| DVAL-017 | Foreign keys shall reference valid records. |
| DVAL-018 | Repeated vendor identifiers shall retain consistent vendor master attributes. |
| DVAL-019 | Restricted data access shall require organizational data access. |
| DVAL-020 | Personal data access shall require applicable data access. |
| DVAL-021 | Missing assessment scores shall remain distinct from zero. |
| DVAL-022 | Risk rating and numerical score consistency shall be evaluated. |
| DVAL-023 | Governed ratings shall retain supporting override or floor references. |
| DVAL-024 | Unauthorized record changes shall be prevented and logged. |
| DVAL-025 | Invalid or incomplete records shall not silently enter final reporting. |
| DVAL-026 | Approved exceptions shall not be recorded as implemented controls. |
| DVAL-027 | Historical original deadlines shall remain preserved. |
| DVAL-028 | Expected vendor tiers shall not overwrite calculated classifications. |
| DVAL-029 | Approved decisions shall retain applicable authority references. |
| DVAL-030 | All public pilot data shall remain fictional. |

Invalid records shall be rejected or quarantined with documented validation errors.

## 43. Data Quality Dimensions

| Dimension | Description |
|---|---|
| Completeness | Required information is available |
| Accuracy | Information correctly represents the intended record |
| Validity | Values comply with approved formats and rules |
| Uniqueness | Duplicate records are appropriately prevented |
| Consistency | Related records contain compatible information |
| Timeliness | Records remain current |
| Referential Integrity | Relationships reference valid records |
| Traceability | Record changes and calculations remain reproducible |

## 44. Data Quality Performance Indicators

| Metric ID | Indicator | Proposed Target |
|---|---|---|
| DQ-001 | Required identifier completeness | 100% |
| DQ-002 | Unique service relationship identifiers | 100% |
| DQ-003 | Valid vendor references | 100% |
| DQ-004 | Active relationships with assigned owners | 100% |
| DQ-005 | Valid mandatory controlled values | 100% |
| DQ-006 | Duplicate service identifiers | Zero |
| DQ-007 | Orphaned assessment records | Zero |
| DQ-008 | Invalid risk scores in final reporting | Zero |
| DQ-009 | Synthetic records passing required import validation | 100% |

These are proposed data quality targets rather than achieved results.

## 45. Data Ownership and Stewardship

| Data Category | Accountable Function |
|---|---|
| Vendor master information | TPRM Program Lead |
| Procurement information | Procurement |
| Business relationship ownership | Business Owner |
| Assessment results | TPRM Program Lead |
| Technical control evaluations | Information Security |
| Privacy assessments | Privacy Office |
| Risk acceptance decisions | Authorized Risk Approver |
| Exception decisions | Authorized Exception Approver |
| Contractual records | Legal and Procurement according to assigned responsibilities |
| Risk methodology configuration | Authorized risk governance authority |
| Application technical configuration | Authorized Technology function |
| Executive reporting data | TPRM Program Lead |

Detailed accountability shall follow the approved RACI matrix.

Data maintenance permissions shall not automatically establish authority to approve risks or alter governance decisions.

## 46. Data Security and Protection

### DD-026 - Information Protection Requirements

The proposed application shall support:

- Least privilege.
- Role-based access requirements.
- Record-level access restrictions where applicable.
- Authorized data modification.
- Secure evidence references.
- Traceable material changes.
- Protection of sensitive information.
- Secure storage of application secrets.
- Appropriate retention and archival.
- Controlled data exports.
- Separation of operational records from development datasets.

The public repository shall not contain:

- Actual vendor assessment reports.
- Employer security documentation.
- Production credentials.
- API keys.
- Personal employee information.
- Customer financial records.
- Actual contractual agreements.
- Production database exports.
- Confidential audit evidence.

Production security controls shall require separate implementation and validation.

## 47. Data Retention and Archival

Vendor, assessment, findings, approval, exception, and monitoring records shall follow applicable enterprise retention schedules.

Historical records shall remain traceable after vendor termination.

Applicable legal holds shall supersede ordinary disposal requirements.

The prototype shall not implement automatic record deletion without controlled authorization requirements.

Actual regulatory retention periods shall be determined according to applicable organizational and legal requirements.

## 48. Proposed Data Validation Configuration

```yaml
schema_version: "1.0"
configuration_status: "proposed"

inventory:
  row_granularity: service_relationship
  expected_pilot_rows: 25
  primary_key: service_id

  identifier_patterns:
    vendor_id: "^VND-[0-9]{6}$"
    service_id: "^SVC-[0-9]{6}$"
    business_unit_id: "^BU-[0-9]{6}$"
    business_owner_id: "^USR-[0-9]{6}$"

  allowed_boolean_values:
    - "true"
    - "false"

  date_format: "%Y-%m-%d"

  risk_ratings:
    - low
    - medium
    - high
    - critical

  data_classifications:
    - public
    - internal
    - confidential
    - restricted

  numeric_constraints:
    risk_score:
      minimum: 0
      maximum: 100

    control_effectiveness:
      minimum: 0
      maximum: 1

    remediation_progress:
      minimum: 0
      maximum: 100

  validation_controls:
    require_unique_service_id: true
    allow_repeated_vendor_id: true
    require_consistent_vendor_master: true
    require_business_unit_reference: true
    require_accountable_owner_before_activation: true
    reject_invalid_controlled_values: true
    preserve_null_risk_scores: true
    reject_or_quarantine_invalid_records: true
    prevent_expected_tier_override: true

  expected_pilot_distribution:
    critical: 5
    high: 8
    medium: 7
    low: 5
```

The configuration is illustrative.

Executable schema validation and database constraints shall be developed and tested separately.

## 49. Proposed Data Validation Test Scenarios

| Test ID | Scenario | Expected Result |
|---|---|---|
| DD-TC-001 | Valid synthetic inventory record submitted | Record passes validation |
| DD-TC-002 | Missing vendor identifier | Validation fails |
| DD-TC-003 | Invalid service identifier format | Validation fails |
| DD-TC-004 | Duplicate service identifier | Duplicate rejected |
| DD-TC-005 | Same vendor provides two different services | Both relationships permitted |
| DD-TC-006 | Same vendor identifier has conflicting vendor names | Consistency validation fails |
| DD-TC-007 | Missing required business owner before activation | Activation blocked |
| DD-TC-008 | Unknown business unit identifier | Referential validation fails |
| DD-TC-009 | Invalid Boolean value | Validation fails |
| DD-TC-010 | Invalid calendar date | Validation fails |
| DD-TC-011 | Unrecognized vendor tier | Validation fails |
| DD-TC-012 | Risk score exceeds 100 | Validation fails |
| DD-TC-013 | Risk score is negative | Validation fails |
| DD-TC-014 | Missing residual risk score | Null retained |
| DD-TC-015 | Control effectiveness exceeds 1 | Validation fails |
| DD-TC-016 | Restricted data access true but data access false | Consistency validation fails |
| DD-TC-017 | Assessment references unknown service | Record rejected |
| DD-TC-018 | Expiration date precedes effective date | Validation fails |
| DD-TC-019 | Original remediation deadline overwritten | Unauthorized change prevented |
| DD-TC-020 | Terminated vendor retains historical assessments | Historical records preserved |
| DD-TC-021 | Expected tier differs from calculated tier | Discrepancy reported |
| DD-TC-022 | Approved exception marked as implemented control | Invalid status prevented |
| DD-TC-023 | Risk acceptance attempts automatic score reduction | Unsupported modification prevented |
| DD-TC-024 | Unauthorized user attempts material record change | Access denied and event logged |
| DD-TC-025 | Dataset contains 25 valid service relationships | Pilot row-count validation passes |
| DD-TC-026 | Dataset contains an unexpected additional column | Schema mismatch reported |
| DD-TC-027 | Required response missing | Final assessment blocked |
| DD-TC-028 | Historical assessment uses older configuration | Original version retained |
| DD-TC-029 | Invalid foreign key in exception record | Record rejected |
| DD-TC-030 | Risk acceptance expires | Effective authorization becomes invalid |

These scenarios represent proposed validation requirements.

Actual test results shall be documented during application implementation.

## 50. Requirements Traceability

| Data Component | Related Requirements |
|---|---|
| Vendor inventory | BR-002, POL-001, STD-001, STD-002 |
| Relationship ownership | BR-003 |
| Vendor intake | POL-002, STD-003 |
| Inventory functional requirements | FR-001 to FR-008 |
| Inherent risk records | FR-017 to FR-023 |
| Vendor tiering | FR-024 to FR-028 |
| Due diligence records | FR-029 to FR-040 |
| Residual risk records | FR-041 to FR-046 |
| Findings and remediation | FR-047 to FR-053 |
| Approval records | FR-054 to FR-059 |
| Continuous monitoring | FR-060 to FR-066 |
| Reassessment scheduling | FR-067 to FR-071 |
| Contractual records | FR-072 to FR-077 |
| Offboarding records | FR-078 to FR-083 |
| Mandatory gate results | STD-016, RAM-034 |
| Risk scoring configuration | RAM-040 |
| Assessment data requirements | RAM-041 |
| Records retention | POL-023, STD-038 |
| Controlled automation | POL-024, STD-040, STD-041 |

Traceability references shall be reconciled with the governing requirements catalog before implementation.

## 51. Implementation Roadmap

| Stage | Deliverable |
|---|---|
| Stage 1 | Vendor inventory data dictionary |
| Stage 2 | Synthetic vendor inventory CSV |
| Stage 3 | Inherent risk questionnaire dataset |
| Stage 4 | Controlled risk scoring configuration |
| Stage 5 | Python data validation |
| Stage 6 | Automated risk calculations |
| Stage 7 | Relational database implementation |
| Stage 8 | Workflow and authorization integration |
| Stage 9 | Application interface development |
| Stage 10 | Executive reporting and end-to-end validation |

Development stages may overlap where appropriate.

The initial implementation shall prioritize reproducible data validation and risk calculations.

## 52. Data Dictionary Maintenance

The TPRM Program Lead and designated technical data stewards shall coordinate maintenance of this dictionary.

Material changes shall include:

- Proposed field or entity changes.
- Business justification.
- Affected records.
- Data migration requirements.
- Validation impact.
- Reporting impact.
- Security impact.
- Required governance approval.
- Updated schema version.
- Supporting test requirements.

Historical records shall remain compatible or be migrated through controlled procedures.

## 53. Approval and Authorization

| Approval Authority | Status |
|---|---|
| Executive Risk Management Committee | Pending - Simulated |
| Enterprise Risk Management | Pending - Simulated |
| Information Security | Pending - Simulated |
| TPRM Program Lead | Draft Prepared |
| GRC Engineering Validation | Pending Implementation |
| Data Quality Validation | Pending |
| Database Implementation | Planned |

## 54. Document Revision History

| Version | Author | Description |
|---|---|---|
| 1.0 | Motunrayo Bamiro | Initial enterprise vendor inventory data dictionary and conceptual data architecture |

---

## Portfolio Disclaimer

This document is part of an independent professional cybersecurity portfolio developed for Nexora Financial Group, a fictional financial services organization.

All vendors, business relationships, user identifiers, data structures, record examples, data quality targets, and application requirements are proposed or simulated.

The data dictionary does not represent an implemented production database or independently validated enterprise application.

No confidential employer information, actual vendor assessment records, production credentials, or proprietary organizational data are included.

---

**Developed by Motunrayo Bamiro, CISA**

Cybersecurity Governance | Third-Party Risk Management | Data Architecture | GRC Engineering | Compliance Automation
