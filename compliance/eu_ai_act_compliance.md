# EU AI Act Assessment — AAA Purchase Invoice Assistant

Author: Sandra Obregon.
Assessment date: 1 December 2026.
Status: preliminary project assessment, not a certification.
Scope: synthetic MVP and proposed purchase-invoice pilot.

## 1. Executive conclusion

The intended function is to extract invoice data and prepare an Excel
draft for human review.

Our preliminary assessment is non-high-risk for this intended use.
The system does not perform a prohibited practice or an identified
Annex III high-risk function.

This conclusion depends on the purpose and actual deployment.
It does not mean that accounting mistakes are harmless or that
privacy, transparency and other legal duties disappear.

The current synthetic MVP is not approved for real client data
or production accounting imports.

## 2. Territorial applicability comes first

AAA and the initial client process are in Peru.

The AI Act can apply to providers placing systems on the EU market
or putting them into service in the EU, to deployers located in the EU,
and to relevant third-country providers or deployers when system
outputs are used in the EU.

Therefore, Peru as the client location does not settle the question.

The developer's professional activities in Spain, any EU-based use,
the contractual provider and the location where outputs are used
must be assessed before commercial deployment.

Using a European endpoint does not by itself decide the system's
territorial scope.

Article 2(8) excludes certain research, testing and development before
market placement or putting into service. Real-world testing is not
covered by that exclusion.

The current synthetic classroom development may fall within this
development context. Do not assume that a real client pilot or
commercial release is exempt because it started as a student project.

## 3. Roles

The application combines Streamlit, n8n and an OpenAI model.

- OpenAI supplies the underlying general-purpose model.
- The organisation developing and supplying the complete branded
  invoice application may be the AI-system provider.
- AAA may be the deployer when using that application.
- If AAA develops or puts its own branded system into service,
  it may also have provider responsibilities.
- Employees operate under the organisation's authority.

These roles must be confirmed in the commercial arrangement.
Buying an API does not transfer all application responsibilities
to the model supplier.

This project does not train or supply its own general-purpose model.

## 4. Classification reasoning

### Step 1: Identify the intended purpose

The system extracts visible purchase-invoice fields, flags basic
issues and creates an unapproved Excel draft.

It does not decide supplier eligibility, creditworthiness,
employment, access to services or a person's legal rights.

### Step 2: Check prohibited practices — Article 5

The intended function does not involve social scoring, prohibited
manipulation, exploitation of vulnerabilities or prohibited biometric
or surveillance uses.

No prohibited practice is identified within the stated scope.

### Step 3: Check regulated products — Article 6(1) and Annex I

This application is not intended as a safety component of a regulated
product requiring the relevant third-party conformity assessment.

No Article 6(1) high-risk route is identified.

### Step 4: Check Annex III — Article 6(2)

The stated use does not perform an Annex III function such as
employment assessment, education decisions, credit scoring,
essential-service eligibility or law-enforcement assessment.

Working with financial documents does not automatically make an
application a credit-scoring system.

No Annex III high-risk route is identified for this intended use.

### Step 5: Do not use human review as the sole reason

Human review is a useful control. It does not automatically remove
a system from high-risk classification.

The main reason for our conclusion is that the intended function
does not match an identified Article 6 high-risk category.

We are not relying on the Article 6(3) exception for a system that
otherwise falls within Annex III.

### Step 6: Check transparency separately — Article 50

Article 50 contains specific obligations for certain systems.

For direct interaction, assess whether the interface constitutes
direct AI interaction under Article 50(1). The app already explains
that AI extracts invoice data and that review is required.

For generated text, assess Article 50(2), including its exception
where a system does not substantially alter the input data or its
meaning. Faithful extraction may support that analysis, but model
errors and future functionality must be considered.

The current application does not create deepfakes, recognise emotions,
categorise biometrics or publish public-interest articles.

A visible AI label is not proof of compliance with any applicable
machine-readable marking obligation.

Transparency applicability and any required implementation must be
confirmed before release.

## 5. Applicable requirements and voluntary controls

| Area | Assessment | Action |
| --- | --- | --- |
| Prohibited practices | None identified in stated use | Prevent scope changes into prohibited purposes |
| AI literacy — Article 4 | Relevant if the Act applies | Support staff understanding of AI, limitations and review duties; retain training records |
| Transparency — Article 50 | Assess specific provisions, not a blanket label | Keep clear disclosure; resolve any marking requirements |
| High-risk requirements | Not identified as mandatory for current purpose | Use proportionate testing, logs and oversight as good practice |
| GDPR and other laws | Separate assessment required | Complete the data-protection review |
| Changes of purpose | Can affect classification | Reassess before adding consequential decisions |

Do not describe voluntary controls as completed mandatory
high-risk conformity requirements.

## 6. Conformity Assessment Summary

### System and assessment boundary

This internal summary covers the current synthetic invoice assistant:
image upload, AI extraction, basic checks, human correction and draft
Excel generation.

It is not an EU declaration of conformity, a certificate or a
completed third-party assessment.

### Classification conclusion

No prohibited use, regulated-product safety function or Annex III
high-risk purpose is identified in the current scope.

On this basis, the formal high-risk conformity-assessment route is
not identified as required for this intended use.

This does not justify an AI Act CE mark or a claim that the product
is certified compliant. Any other applicable product rules require
their own assessment.

### Evidence reviewed

Round 1 contains 10 similar synthetic development invoices:
106/110 fields matched, with 6/10 invoices fully matching.

Four supplier ID extraction errors were observed.
The mean 3.382-second duration excludes human work.

Round 2 functional checks confirmed review, manual corrections,
accounting inputs and draft workbook downloads. Error simulations
returned EXTRACTION_ERROR and approved false.

A single PEN template example was manually checked.
This is limited development evidence, not production acceptance.

### Existing controls

- Synthetic-only demonstration.
- Authenticated webhook.
- Credentials kept outside source code.
- Image text treated as document data in the extraction prompt.
- Basic deterministic checks.
- Human correction interface.
- Draft warnings and approved false.
- Identifiers written as text in Excel.
- Separate original values and saved corrections.

### Gaps

No durable approval record, production access system, full tax
validation, broad independent evaluation, controlled CONCAR import
acceptance or verified real-data processing arrangements exist.

The test webhook is temporary. Operational logging, retention,
provider contracts and incident procedures require confirmation.

### Release decision

Continue synthetic demonstration and documentation.

Do not authorise real-data production from this summary.
Before a real-data pilot, confirm legal scope and roles, data handling,
provider arrangements, access, retention, testing and human controls.

Before controlled accounting import, require supervisor approval
and acceptance of the export in an authorised test process.

### Review responsibility

Management and the technical owner must approve the final deployment
scope with accounting and privacy/legal input.

Repeat the assessment after changes to purpose, users, model,
data, geography or automatic actions.

## 7. Technical Documentation Outline

Maintain the following sections as the system develops:

1. System identity, version, owner and intended purpose.
2. Users, operating environment and out-of-scope uses.
3. Architecture and data-flow diagram.
4. Model, prompts, parameters and service dependencies.
5. Input data, references, licences and dataset separation.
6. Validation rules, tax limits and export mappings.
7. Human review, correction and approval design.
8. Evaluation methods, results and known failure cases.
9. Security, credentials, access and retention.
10. Monitoring, incidents, fallback and change management.
11. Territorial scope, legal roles and transparency analysis.
12. Installation, user instructions and release decisions.

This outline is a documentation plan. It is not a claim that a
high-risk Annex IV technical file has been completed.

## 8. Reassessment triggers

Reassess if the system begins to:

- Score people or suppliers for credit or eligibility.
- Support employment or other consequential personal decisions.
- Make automatic accounting or payment decisions.
- Process new categories of personal data.
- Serve new jurisdictions or clients.
- Generate content beyond faithful extraction.

## 9. Sources

Official sources reviewed on 1 December 2026:

- AI Act, Article 2:
  https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-2
- Article 4:
  https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-4
- Article 6:
  https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-6
- Annex III:
  https://ai-act-service-desk.ec.europa.eu/en/ai-act/annex-3
- Article 50:
  https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50
- Official legal text and current version:
  https://eur-lex.europa.eu/eli/reg/2024/1689

The Commission service-desk pages identify the consolidated version
used. The legislation is authoritative; explanatory summaries are
not a substitute for the legal text.

Project evidence:
use_case_definition.md, roi_risk_assessment.md,
feedback/round1_decision.md and saved development evidence.