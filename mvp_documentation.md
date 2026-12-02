# AAA Purchase Invoice Assistant — MVP Documentation

Author: Sandra Obregon.
Updated: 1 December 2026.

## Purpose

The MVP helps a user extract invoice data, review and correct it,
enter accounting details and download a draft Excel workbook.

This version uses synthetic invoices only.
It does not approve accounting entries or import into CONCAR.

## Tools

- Python 3.11.
- Streamlit: local user interface.
- Pillow: image readability checks.
- python-dotenv: local configuration.
- openpyxl: Excel draft generation.
- n8n: workflow and service credentials.
- OpenAI GPT-4o mini: image extraction.
- LangSmith: extraction and validation monitoring.

The app calls n8n. It does not make a separate OpenAI extraction call.

## Repository structure

- `mvp/app.py`: interface, webhook request, review and downloads.
- `mvp/concar_export.py`: purchase-template draft generation.
- `mvp/templates/concar_purchase_template_blank.xlsx`: blank template.
- `mvp/evidence/`: synthetic screenshots and exported examples.
- `poc/poc_workflow.json`: adapted n8n workflow used by the MVP.
- `poc/evidence/`: saved synthetic webhook results.
- `n8n/workflow.json`: original Round 1 POC.
- `requirements.txt`: Python dependencies.
- `.env.example`: configuration example without credentials.
- `.env`: private local configuration, excluded from Git.

## Installation

From the repository root, with Python 3.11 available:

```bash
python -m pip install -r requirements.txt
```

Required packages are:

- Pillow
- streamlit
- openpyxl
- python-dotenv

Create a private `.env` file in the repository root.

Configure:

```dotenv
N8N_WEBHOOK_URL=YOUR_N8N_WEBHOOK_URL
N8N_WEBHOOK_TOKEN=YOUR_PRIVATE_WEBHOOK_TOKEN
N8N_TIMEOUT_SECONDS=60
```

Replace the placeholders locally.
Never commit the populated `.env` file.

The app uses these three variables. OpenAI and LangSmith credentials
are configured privately in n8n.

The n8n workflow does not read the local `.env` file.
Its LangSmith destination is configured in the logging node,
using project `aaa-invoice-extraction-round2`.

## n8n setup

1. Import `poc/poc_workflow.json`.
2. Configure authorised OpenAI and LangSmith credentials.
3. Configure Header Auth for Receive invoice:
   header name `x-aaa-token`.
4. Set the private header value to match N8N_WEBHOOK_TOKEN.
5. Confirm the webhook uses POST and the configured path.
6. Confirm Field Name for Binary Data is `invoice_image`.
7. Confirm Respond uses the Respond to Webhook node.
8. Remove pinned or simulated output data before real extraction.

The main workflow is:

Receive invoice → Prepare monitoring → Analyze image →
Code in JavaScript → Log to LangSmith → Return extraction result.

Return extraction result reads the validation result from
Code in JavaScript, not the LangSmith response.

Analyze image and Log to LangSmith are configured to continue
using regular output on error. The validation code recognises
an extraction error and keeps approved false.

Prepare monitoring passes the image and selected monitoring fields.
It does not copy webhook authentication headers downstream.

## Upload limit configuration

Place `.streamlit/config.toml` in the repository root with
`maxUploadSize = 10` under `[server]`. The user confirmed that starting
with `--server.maxUploadSize 10` displays the 10 MB uploader limit.

## Run locally

From the repository root:

```bash
python -m streamlit run mvp/app.py --server.maxUploadSize 10
```

Open the Local URL printed in the terminal, normally:

http://localhost:8501

Stop the app with Control + C.

The local app is not a public hosted service.

## Use the test webhook

The current configuration uses the n8n test URL.

Before each extraction:

1. Click Execute workflow in n8n.
2. Wait for the webhook to listen.
3. Return to the app and submit one image.

The test listener is temporary. A 404 can mean it is not listening.

A controlled service deployment requires an authenticated published
webhook and the corresponding URL in the app configuration.
This deployment has not been verified.

## Interface layout

The invoice preview and editable review fields appear side by side.
After saving the review, section 03 appears below both columns at full
width, with accounting fields arranged vertically.
Technical JSON and saved-draft JSON are not displayed in the user interface.
The saved drafts still support the Excel outputs; this is not accounting approval.
The optional review Excel remains in a collapsed section after the main flow.

## User workflow

1. Upload a synthetic PNG or JPEG.
2. Inspect the image preview.
3. Start the n8n test listener.
4. Click Extract invoice data once.
5. Read the extracted fields and validation alerts.
6. Compare every field with the image.
7. Correct values in Human review.
8. Click Save review draft.
9. Enter the accounting date, voucher, accounts and cost centre.
10. Click Save accounting draft.
11. Click Add invoice to monthly draft.
12. Upload the second synthetic invoice and repeat the review and accounting steps.
13. Use another comprobante in the same accounting year and month.
14. Download monthly CONCAR draft to get one workbook containing both invoices.

Main flow: review and save → complete accounting details → add to
monthly draft → repeat for another invoice → download one CONCAR draft. Downloading a review workbook is optional.
It is available in the collapsed Optional · Download review Excel section
after the main workflow and does not block accounting inputs or export.

After editing either form, save that form again before downloading.
Downloads use saved drafts, not unsaved form edits.

Drafts are held in session memory.
They may be lost when the session ends or the server restarts.

## Output files

### Review workbook

The optional review download contains:

- Read me: synthetic draft status and approval false.
- Review comparison: original AI values, saved corrections and changes.
- Original alerts: alerts from the initial extraction.

Edited values are not automatically revalidated.

### CONCAR template draft

The export preserves the three header rows and writes saved invoices
to consecutive rows starting at row 4 of CargaComprasMasivo.

Main mappings:

| Column | Source |
| --- | --- |
| B | Standard configuration: 11 |
| C | Human-entered voucher |
| D | Human-entered accounting date |
| E | Reviewed invoice date |
| F | Reviewed due date, when present |
| G | Standard configuration: FT |
| H | Reviewed invoice number |
| I | Standard configuration: 6 |
| J | Reviewed supplier ID |
| K | Reviewed supplier name |
| L | PEN to MN; USD to US |
| M | Reviewed taxable base |
| N | Reviewed IGV amount |
| S | Reviewed total |
| X | M: Compra |
| AD | Human-entered payable account |
| AE | Human-entered expense account |
| AF | Human-entered cost centre, when applicable |
| AJ | Reviewed IGV rate |

Column Y remains blank.

The workbook includes an additional Draft status sheet.
It is named as a synthetic draft that must not be imported.

The template writer preserves identifiers as text, including
leading zeros. It writes text as text rather than Excel formulas.
Amounts and dates use numeric and date cell types.

## Temporary monthly draft

The session holds copies of saved invoice and accounting data.
Changing the uploaded image resets the individual extraction, while
invoices already added to the monthly draft remain in the session.
No database or persistence is included. The list may be lost when the
session ends or the server restarts.

All rows must have the same accounting year and month. Each invoice
needs a different comprobante. The builder rejects duplicate image IDs,
duplicate supplier-ID/invoice-number pairs and repeated comprobantes
within the current batch. These are local checks, not CONCAR lookups.
The user can remove the last invoice or clear the full monthly list.
To change an added invoice, remove it and add the corrected saved data.

The final workbook keeps the three header rows, writes invoices from
row 4 onward and includes the Draft status sheet with period, invoice
count and response IDs. All entries remain unapproved synthetic drafts.

Automated export checks used two simulated entries: separate rows,
PEN/USD mappings, text identifiers, formula-safe text and unapproved
status passed. Empty batches, duplicates and mixed periods were rejected.
The user confirmed local testing of the two-invoice flow and monthly
workbook download. This is a functional demonstration, not a production
volume test or a measured time-saving study.

## Basic validation and error handling

The application checks:

- Required webhook configuration.
- A positive timeout value.
- Non-empty image and a 10 MB application size check.
- Readable PNG or JPEG content.
- HTTP authentication and webhook availability errors.
- Connection failures and timeouts.
- JSON response format.

The extraction workflow checks required fields, supplier ID length,
all-zero synthetic identifiers, currency, monetary formats and
base plus IGV against total.

Simulated API errors and invalid JSON return EXTRACTION_ERROR
with approved false.

Accounting-form checks include required date and accounts,
a six-digit voucher, a month prefix matching the accounting date,
and a sequence greater than 0000.

The template writer checks supported field formats, lengths,
dates and rates. It rejects a missing template or purchase data
remaining below the header rows.

A timeout does not prove the request was cancelled.
Check the n8n execution before retrying.

## Verified development checks

User checks confirmed:

- Upload and extraction through the app.
- Result retention during interaction.
- Saving a supplier ID correction.
- Empty accounting fields producing errors.
- Saving populated accounting details.
- Review workbook download and its three sheets.
- CONCAR draft download and mapped cells for one PEN example.
- Approved remaining false.
- Simulated API-error and invalid-JSON validation responses.

- Changing the invoice clears the previous individual fields and downloads.
- Extracting the next invoice displays its own data.
- The user confirmed the two-invoice session flow and one monthly draft download.

These checks do not establish production reliability.

## Limitations and pending checks

- Synthetic demonstration only.
- One standard invoice is extracted and reviewed at a time; saved invoices
  can be combined in one temporary monthly draft.
- No real CONCAR import acceptance test.
- No SUNAT verification or account-catalogue check.
- Duplicate vouchers are checked inside the temporary batch only;
  no check against CONCAR or earlier sessions.
- No full IGV-rate consistency check.
- No persistent approval record or user-role system.
- No SIRE matching, credit notes or detracciones.
- Document switching was confirmed by the user. PEN/USD mapping passed
  simulated export checks; broader live USD and failure tests remain pending.
- No measured time savings or business error reduction.

Original extraction alerts describe the AI output.
They are not recalculated automatically after manual corrections.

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

## Presentation and MVP recording

The presentation lasts 10 minutes and includes a 2–4 minute MVP demo.
There is no separate POC demo for the unchanged use case.


The user confirmed completion of `AAA_MVP_demo.mov`, duration 3:11.
The reported duration is within the required 2–5 minute range.
Intended repository path: `mvp/demo/AAA_MVP_demo.mov`.
The recording was not supplied for inspection here. Confirm its placement,
playback and audio locally before presentation.

The recording should show upload, extraction, alerts, a human correction,
accounting inputs, adding two invoices to one monthly draft and downloading
the workbook with both rows.

Use synthetic data and hide credentials, headers and private
configuration. Keep the recording ready as the presentation backup.

Use `mvp/demo/AAA_MVP_demo.mov` as the local backup reference.
The 10-minute presentation allocates 3:11 to the demo and 6:49 to slides.
Use the live demonstration or backup recording in this slot, not both.
