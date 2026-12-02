# AAA Purchase Invoice Assistant — Use Case Definition

Author: Sandra Obregon.
Updated: 1 December 2026.
Round 1 decision: KEEP the industry and use case.

## Business problem and company profile

AAA is a business consulting and accounting services company in Peru
with 25 employees. This project covers purchase invoices for one client.

An assistant receives paper documents, scans or photographs them,
copies the values into an Excel purchase template and prepares a batch
for CONCAR. The wider process includes comparison with SIRE records.

Reported discovery estimates are:

- 900 purchase documents per month.
- Four hours per working day on template entry.
- Around 10% of documents with at least one error.

Assuming 22 working days gives 88 entry hours per month.
These are reported estimates, not independently measured records.

Scanning, review, correction and reconciliation have not been timed
separately. Different layouts, image quality, supplier identifiers and
tax values make the task difficult. Errors can create rework or
incorrect accounting records.

## Proposed solution and system type

The assistant uploads an invoice image. AI extracts visible values.
Fixed validation rules flag basic issues. The assistant reviews and
corrects the values, enters accounting details and downloads an Excel
draft using the supplied purchase template.

This is human-assisted document extraction and workflow automation.
It uses a multimodal language model for image content and deterministic
rules for validation and column mapping.

It does not make autonomous accounting decisions.

AI may help with variable document layouts. However, the pilot should
compare it with manual entry, existing OCR tools and structured invoice
files where available. Structured data may remove the need for image
extraction. No comparative benchmark has been completed.

## Stakeholders

| Stakeholder | Main interest | Responsibility |
| --- | --- | --- |
| AAA management | Useful capacity and justified cost | Approve pilot scope, budget and decision gate |
| Accounting assistant | Less copying and clear exceptions | Review values and enter accounting details |
| Accounting supervisor | Correct records and accountability | Define checks and future approval process |
| Client | Confidentiality and accurate records | Authorise access through agreed arrangements |
| Technical owner | Reliable operation and support | Manage configuration, credentials and maintenance |
| Privacy/legal adviser | Lawful processing | Review applicability, contracts and safeguards before real data |

## Current MVP workflow

1. The user runs the local Streamlit application.
2. The user selects a synthetic PNG or JPEG invoice.
3. The app checks file size and readability.
4. The app sends the image to an authenticated n8n webhook.
5. n8n prepares monitoring information and calls OpenAI.
6. JavaScript validates required values, supplier ID format, currency,
   amount format and base plus IGV against the printed total.
7. n8n attempts to record a LangSmith trace and returns the result.
8. The assistant compares values with the image and saves corrections.
9. The assistant enters the accounting date, voucher, accounts and
   optional cost centre.
10. The assistant adds a copy of the saved invoice and accounting data
    to a temporary monthly draft.
11. The assistant repeats the individual review for another invoice
    in the same accounting period, using a different comprobante.
12. The app exports one synthetic CONCAR draft containing the batch.
    The separate review workbook download is optional.

The extracted fields are:

- supplier_name
- supplier_id
- invoice_number
- invoice_date
- due_date
- currency
- taxable_base
- igv_rate
- igv_amount
- total_amount
- description

## Excel mapping and human decisions

The monthly CONCAR draft preserves the three header rows and writes
one invoice per row, starting at row 4. A two-invoice demo writes rows 4 and 5.
The batch exists only in session memory and is lost when the session ends
or the server restarts. It remains available while changing invoice images.
Users can remove the last invoice or clear the batch.

The builder checks a common accounting year/month, duplicate image IDs,
supplier-ID/invoice-number pairs and repeated comprobantes within the batch.
These checks do not query CONCAR or earlier sessions.

- PEN maps to MN.
- USD maps to US.
- Column X is M: Compra, confirmed by the user.
- Column Y remains blank.
- The standard-invoice configuration uses subdiary 11,
  document type FT and identity type 6.

The person supplies the accounting date, voucher number, accounts and
cost centre. The accounting month determines the voucher prefix,
not the invoice issue date.

The last-used sequence and duplicate vouchers are not checked
against CONCAR.

The output includes an additional Draft status sheet.
It is a synthetic demonstration file, not an approved import file.

## Observed evidence

Round 1 used 10 synthetic development invoices with similar layouts.

| Measure | Observed result |
| --- | ---: |
| Fields matching references | 106/110 |
| Invoices with all 11 fields matching | 6/10 |
| Mean extraction and validation duration | 3.382 seconds |
| Automatically approved documents | 0/10 |
| LangSmith exports matching n8n outputs | 10/10 |

Four supplier IDs contained 12 zeros instead of the expected 11.
The missing-date and total-difference examples also produced alerts.

Round 2 functional checks confirmed:

- Image upload and extraction display.
- Result retention during interaction.
- Saving manual corrections.
- Required accounting-field validation.
- Downloading the review workbook.
- Downloading the CONCAR template draft.
- Correct mapped cells for one PEN example.
- Simulated API-error and invalid-JSON responses with
  EXTRACTION_ERROR and approved false.

- Changing the invoice clears the previous individual fields and downloads.
- Extracting the next invoice displays its own data.
- The user confirmed the two-invoice session flow and one monthly draft download.

These are development observations. They are not a new accuracy study,
an independent security review, a real-data pilot or a controlled
CONCAR import acceptance test.

No staff time savings, payroll savings or business error reduction
have been measured.

## Expected capacity benefit — Round 2 planning

The base case assumes a 39% gross reduction in manual template entry.
AI extracts invoice fields, so staff review and correct values instead
of typing every field manually. This explains the expected saving,
but does not prove the percentage. The 39% is a planning assumption,
not a measured result.

The model deducts 4 additional staff hours/month for review, correction,
upload, exceptions and any extra scanning or export work above the manual
baseline. These hours are deducted once, after the gross entry saving.
The allowance is not measured and must be increased if full incremental
handling takes longer. Existing work that is identical in both processes
cancels in the comparison; it must still be timed in the pilot.
Technical maintenance is already priced in the USD 84.25 monthly cost
and must not be charged a second time through this staff allowance.

From 88 entry hours/month,
this releases 34.32 gross hours. Deducting 4 additional handling hours
leaves 30.32 net hours/month, valued at USD 303.20 at USD 10/hour.
After USD 84.25 monthly operations, the monthly contribution is USD 218.95.

With USD 1,540 upfront, costs from month 1 and no credited benefits in
months 1–2, estimated capacity-value ROI is 18.86% at 12 months and
125.43% at 36 months. Break-even is approximately 9.80 months from
initiation, during month 10. These are assumptions, not measured returns.

See `roi_risk_assessment.md` for scenarios, formulas and exclusions.
The pilot must compare all human work for equivalent manual and assisted
tasks, including supervisor effort, failures, retries and duplicate work.
Keep model latency separate; count waiting that prevents other work.
The 20% full-process pilot target is separate from the 39% gross-entry
assumption and does not by itself validate the ROI.

## Proposed success criteria

These targets have not yet been achieved.

| Outcome | Target | Measurement |
| --- | --- | --- |
| Extraction accuracy | At least 95% exact field match before correction | Separate labelled evaluation set with varied layouts and image quality |
| Active handling time | At least 20% lower time for comparable tasks | Paired manual and assisted work including scanning, upload, review, correction and export |
| Accounting control | Zero unapproved imports | Keep import outside the MVP; require a supervisor-approved process before pilot import |
| Export quality | All agreed mappings correct in controlled cases | Compare saved values with cells; test PEN, USD, dates, missing values and identifiers |
| Failure handling | No usable accounting output after extraction failure | Test service failures, invalid responses and stale-session cases |

Report critical supplier, invoice and tax errors separately.
An overall field score alone is not enough for deployment.

## Out of scope and current limitations

The current application is a local synthetic demonstration for one
standard invoice extracted and reviewed at a time, with a temporary
monthly batch for the saved drafts.

Out of scope:

- Real client documents.
- Automatic CONCAR upload or tax filing.
- SIRE matching.
- Credit/debit notes and detracciones.
- Mixed tax structures and non-taxable purchase workflows.
- Automatic account or cost-centre decisions.
- Automatic bulk extraction and PDF ingestion.
- User roles and a persistent approval database.

The system does not verify SUNAT status, account-catalogue membership,
duplicate vouchers against CONCAR or full tax correctness.
Duplicate comprobantes inside the current batch are rejected.

The workflow checks base plus IGV against total. It does not verify
IGV against the printed rate. Saved corrections are not automatically
revalidated tax data.

Drafts are stored in session memory. Saving a correction is not a
durable approval record. The current test webhook requires a manual
n8n test execution.

A controlled deployment requires an authenticated published endpoint,
approved hosting, access controls, retention decisions and more tests.

## Evolution from Round 1

The industry and use case remain unchanged.

Round 1 demonstrated extraction, basic checks and monitoring.
Round 2 adds an interactive application, human correction, accounting
inputs, a temporary monthly batch and Excel draft downloads.

The teacher's clarification on 1 December says to retain the original
POC, add short POC documentation and focus on the working MVP,
run documentation and a 2–5 minute MVP recording.

A separate POC recording is not required for this unchanged use case.

The Round 1 decision proposed recorded approval before export.
The current MVP exports clearly labelled unapproved synthetic drafts
instead. This is a documented limit, not completion of that proposed
approval control.

Formal approval and controlled import acceptance remain pilot
prerequisites.

## Response to Round 1 feedback

| Recommendation | Response and remaining work |
| --- | --- |
| Include scanning and review in value estimates | ROI deducts extra assisted-process effort; full timing remains pending |
| Add layouts, image conditions and realistic synthetic IDs | Separate evaluation is planned; current evidence remains development data |
| Improve supplier ID and IGV checks | Format checks exist; check-digit, rate consistency and external validity checks are incomplete |
| Show per-invoice results | Existing results can support a chart; no new chart is claimed |
| Strengthen sector research | Retain existing research and add relevant external sources |
| Consider SIRE as an independent check | Future extension after the core pilot |
| Show cost per run | Token-based estimate documented; native automatic cost tracking not claimed |

## Sources

- README.md
- feedback/round1_decision.md
- cost_estimation/assumptions.md
- cost_estimation/cost_timeline.md
- Saved Round 1 results and monitoring evidence.
- Round 2 functional checks and evidence under poc/evidence/
  and mvp/evidence/.
- Teacher clarification shared on 1 December 2026.
