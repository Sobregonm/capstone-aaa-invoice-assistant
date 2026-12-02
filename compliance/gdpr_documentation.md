# Data Protection Assessment — AAA Purchase Invoice Assistant

Author: Sandra Obregon.
Assessment date: 1 December 2026.
Status: preliminary assessment and proposed controls.
Real-data processing is not approved.

## 1. Scope and applicability

AAA's initial business process is in Peru.
GDPR does not apply automatically to every Peruvian organisation.

Assess each organisation and processing activity under Article 3:

- Processing in the context of an EU establishment may fall under
  GDPR even when the people or documents are outside the EU.
- Offering goods or services to people in the EU or monitoring their
  behaviour there may trigger Article 3(2).
- The developer's professional activities in Spain require assessment.
- Using an EU processor does not automatically make its non-EU client
  subject to all GDPR controller duties.
- Choosing an EU endpoint does not establish compliance or prove
  that all access and processing stay in the EU.

The current demonstration uses fictional invoice content.
Provider accounts, IP addresses, user identifiers and technical logs
may still contain personal data.

For a future Peruvian deployment, assess Peru's Law 29733 and its
current regulation, including Decreto Supremo 016-2024-JUS.
This GDPR document does not replace that local assessment.

## 2. Data and people

Potential real invoice data includes:

- Sole trader names and identifiers.
- Contact names, addresses, telephone numbers or email addresses.
- Invoice numbers, dates and transaction descriptions.
- Financial amounts linked to an identifiable person.
- Bank details or signatures present in a source image.
- Staff account information and technical access logs.

A legal company's name alone is not necessarily personal data.
Information identifying a natural person can be personal data,
even when printed on a business invoice.

Special-category data is not required for this use case.
Some descriptions could reveal sensitive information.
Exclude such documents from the initial pilot and define an
exception process before wider use.

A fictional label does not anonymise real information copied into
a synthetic document. Avoid real names and identifiers.

## 3. Roles and accountability

Proposed roles must be confirmed in contracts:

| Party | Possible role | Required confirmation |
| --- | --- | --- |
| Client | Controller for its accounting purpose | Purpose, legal basis, retention and instructions |
| AAA | Processor for instructed services, or controller for some independent purposes | Assess each activity rather than assigning one role to everything |
| Developer/support organisation | Processor or subprocessor where it accesses client data | Instructions, confidentiality and contract |
| Hosting, n8n, OpenAI and LangSmith entities | Service providers with roles depending on the service and contract | Contracting entity, processing purpose, subprocessors and locations |

Do not assume that every vendor is a processor for every activity.
Providers may have separate responsibilities for account,
billing or security information.

For GDPR-covered processing, Article 28 agreements must address
instructions, confidentiality, security, subprocessors, rights,
incidents, deletion/return and audit arrangements.

## 4. Data-flow map

Current application flow:

Synthetic image on user's computer
→ local Streamlit session
→ authenticated HTTPS n8n webhook
→ OpenAI image extraction
→ n8n JavaScript validation
→ extracted values and metadata sent to LangSmith
→ response to local app
→ human corrections and accounting inputs in session
→ downloaded Excel on the user's computer.

Important storage points:

- Source images remain on the user's device.
- n8n may retain execution inputs, binary images, headers and outputs
  according to its settings.
- OpenAI receives the image and extraction prompt.
- LangSmith receives prompt, extracted values and metadata.
- Invoice images are not deliberately included in LangSmith traces.
- Saved edits and accounting inputs are held in Streamlit session
  memory and are not deliberately sent back to LangSmith.
- Excel downloads are separate local copies.

Removing webhook headers from downstream monitoring does not
remove headers already retained in the webhook execution.

Actual provider retention, hosting locations, support access and
subprocessors must be verified. An EU LangSmith endpoint is not
evidence about every other service.

## 5. Processing activities register

This is a draft register. Retention periods below are proposed
pilot controls, not verified current settings.

| Activity | Purpose and data | Proposed legal basis where GDPR applies | Recipients | Proposed retention |
| --- | --- | --- | --- | --- |
| Image receipt and extraction | Read necessary invoice fields; image may contain personal data | Controller-approved basis; assess legitimate interests and necessity | Authorised staff, hosting/n8n and OpenAI | Delete temporary pilot images within 7 days after review, subject to justified holds |
| Review and draft export | Correct fields and prepare accounting draft | Same approved accounting purpose | Authorised assistant and supervisor | Session until cleared; local drafts up to 30 days unless a justified record policy applies |
| Operational monitoring | Diagnose failures using minimal IDs and status | Separate legitimate-interest assessment for security/reliability | Authorised technical staff and approved logging provider | Up to 30 days for necessary logs |
| Official accounting record | Meet the client's accounting obligations | Determine applicable legal basis and record law | Client and authorised accounting staff | Separate legally approved schedule; not determined by this MVP |

For the initial real-data pilot, avoid sending full personal invoice
values to observability logs where IDs and status are sufficient.

The recurring nature of invoice processing means a small-company
exception should not be assumed to remove record-keeping duties.

## 6. Legal basis and necessity

No legal basis has been approved for real client data.

For a GDPR-covered controller, Article 6(1)(f) legitimate interests
may be a candidate for necessary accounting preparation.
Document the purpose, necessity and balancing test before use.

Assess whether a simpler method can achieve the purpose with less
personal data or fewer external recipients.

Article 6(1)(b) applies only where processing is necessary for a
contract with the data subject. A contract between two companies
does not automatically justify processing every person's data.

Article 6(1)(c) requires an applicable EU or Member State legal
obligation. Do not automatically use a Peruvian tax obligation as
the GDPR basis under that provision.

A processor follows lawful controller instructions and its contractual
duties. A processing agreement is not itself the controller's legal basis.

Consent is not selected as a default shortcut.
Where legitimate interests are used, provide information about the
interest and the right to object.

## 7. Data minimisation and transparency

Before real-data use:

- Collect only documents required for the agreed purpose.
- Exclude unnecessary personal and special-category information.
- Crop or redact irrelevant content where practical.
- Use document IDs instead of personal filenames.
- Minimise logs and disable unnecessary payload retention.
- Provide clear Article 13 or 14 information as applicable.
- Explain AI extraction, human review, recipients, retention,
  rights and transfers.
- Do not reuse invoices for model training or unrelated analytics
  without a separate assessment.

Do not claim vendor no-training, zero-retention or EU-only processing
unless the actual contracted service settings support that statement.

## 8. Short DPIA and screening

### Processing assessed

The highest-risk proposed operation is transmitting real invoice
images to external extraction services and retaining identifiable
results across workflow logs, monitoring and downloads.

### Necessity and proportionality

The purpose is to reduce copying and prepare reviewed accounting
data. Manual work and structured invoice data are alternatives.

Only necessary fields should be extracted.
Raw images should not be retained in observability logs.
No personal scoring or solely automated significant decision is intended.

### DPIA screening conclusion

A GDPR DPIA is required when processing is likely to create high risk
for people's rights and freedoms.

Using AI alone does not automatically settle the requirement.
Assess data sensitivity, scale, linkage, vulnerability, monitoring,
novelty and applicable supervisory-authority lists.

The current synthetic exercise does not establish a high-risk
personal-data processing operation. For the proposed real-data pilot,
complete and approve screening before processing starts.

This preliminary DPIA does not authorise that pilot.

### Risk review

| Risk to individuals | Initial concern | Proposed measures | Remaining issue |
| --- | --- | --- | --- |
| Unauthorised disclosure of invoice information | High | Approved providers, minimisation, access controls, encryption and contracts | Vendor terms and configuration not verified |
| Wrong extraction linked to a person | Medium/high | Original image comparison, correction, supervisor checks and no automatic import | Critical-field performance needs more testing |
| Excess retention and uncontrolled downloads | High | Retention schedule, restricted folders, deletion checklist and backup policy | Deletion across providers and devices not tested |
| Cross-border access without safeguards | High | Map entities and access countries; identify lawful transfer mechanism | Transfer assessment pending |
| Rights requests cannot be fulfilled | Medium/high | Document ID mapping, named owner and provider assistance | No implemented request workflow |
| Staff over-trusts output | Medium/high | Training, visible draft status and meaningful human review | No formal approval record |

Residual risk is not accepted yet. Verify controls and repeat the
assessment with the final provider and deployment arrangements.

If GDPR-covered processing remains high risk after mitigations,
consider prior supervisory-authority consultation under Article 36
before processing.

## 9. Retention and deletion procedure

The proposed 7-day image and 30-day draft/log periods are planning
limits, not claims about current provider behaviour.

The controller must approve exact schedules and lawful exceptions.
Official accounting records may need different statutory retention.

Deletion must cover:

1. Local uploads and temporary copies.
2. n8n executions and binary storage.
3. Extractor-provider storage as contractually supported.
4. Monitoring traces.
5. Downloaded Excel files and shared copies.
6. Backups according to an approved expiry policy.

Record holds and deletion exceptions.
Do not promise immediate deletion from all backups without verifying
the actual capabilities and schedules.

## 10. Data subject rights

Name a responsible contact before real-data use.
The controller leads responses; processors assist.

Procedure:

1. Receive and record the request securely.
2. Verify identity proportionately.
3. Locate records using approved document and subject references.
4. Assess access, rectification, erasure, restriction, objection
   or portability as applicable.
5. Apply legal retention exceptions where justified.
6. Instruct processors and document the outcome.
7. Respond without undue delay and normally within one month.
   Where a lawful extension applies, inform the person within
   the initial month and explain the reasons.

Erasure is not absolute. Portability does not apply to every record.
Do not delete mandatory accounting records without legal review.

The current MVP has no automated rights-request feature.
This procedure is proposed, not operationally tested.

## 11. Third parties and international transfers

Before real data, record for each provider:

- Contracting legal entity and role.
- Hosting, storage and support-access locations.
- Subprocessors and authorisation process.
- Security measures and incident notification.
- Retention and deletion capabilities.
- Training and secondary-use terms.
- International transfer mechanism where required.

For transfers subject to GDPR Chapter V, assess an applicable
adequacy decision or Article 46 safeguards such as SCCs, with the
necessary transfer assessment and supplementary measures.

Do not assume that an adequacy mechanism covers a provider without
checking the entity, service and any required certification.

Access from Peru or other non-EEA locations may need transfer analysis
when GDPR-covered data is made available to another entity.

A European endpoint alone does not resolve international transfers.

## 12. Security and incident response

Existing development controls include a private webhook token,
credentials outside source code, downstream header minimisation
and synthetic-only demonstration.

Before real-data use, implement or verify:

- Named accounts, least privilege and strong authentication.
- Authorised HTTPS endpoints and service access.
- Device and storage protection.
- Secret rotation and repository checks.
- Logging without unnecessary invoice payloads.
- Backup, deletion and access review.
- Incident ownership and staff instructions.

If a breach occurs, contain it, preserve necessary evidence and assess
affected data and people.

Processors notify the controller without undue delay.
Where GDPR requires supervisory notification, the controller acts
without undue delay and, where feasible, within 72 hours of awareness.
Inform individuals where the applicable high-risk threshold is met.

These procedures are not yet verified through an incident exercise.

## 13. Approval gate

Before real client documents:

- Confirm GDPR and Peruvian-law applicability.
- Confirm controller/processor roles.
- Approve legal basis and privacy information.
- Complete contracts and transfer assessment.
- Verify retention, access and deletion.
- Complete DPIA screening and any required full DPIA.
- Approve the pilot scope with management and the accounting supervisor.

Current decision: continue synthetic demonstration only.

## 14. Sources

Reviewed on 1 December 2026:

- GDPR:
  https://eur-lex.europa.eu/eli/reg/2016/679
- EDPB territorial scope:
  https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-32018-territorial-scope-gdpr-article-3-version_en
- EDPB practical compliance:
  https://www.edpb.europa.eu/sme/be-compliant/be-compliant_en
- EDPB individual rights:
  https://www.edpb.europa.eu/sme/be-compliant/respect-individuals-rights_en
- European Commission obligations:
  https://commission.europa.eu/law/law-topic/data-protection/information-business-and-organisations/obligations_en
- Peru, Decreto Supremo 016-2024-JUS:
  https://www.gob.pe/institucion/anpd/normas-legales/6554453-n-016-2024-jus

Project sources:
use_case_definition.md, roi_risk_assessment.md,
mvp_documentation.md and saved development evidence.