# AAA Purchase Invoice Assistant

Round 2 capstone — Sandra Obregon
Ironhack AI Consulting Bootcamp

## Business context

AAA is a business consulting company in Peru with 25 employees.

For one client, an assistant receives purchase documents on paper,
copies the data into an Excel template and uploads it in a batch
to CONCAR.

Reported estimates are:
- 900 purchase documents per month.
- Four hours per working day filling the template.
- Around 10% of documents with at least one error.

These are discovery estimates, not independently measured records.

## Proposed solution

AI extracts visible invoice fields from an uploaded image.
Basic validation rules flag issues for human review.

The assistant remains responsible for reviewing the values.
Expense accounts and cost centres require human input.

Round 1 demonstrated extraction, basic validation and monitoring.
Round 2 adds a local Streamlit MVP with human correction, accounting
inputs and a temporary monthly batch for one combined CONCAR-template
draft Excel download. The review workbook download is optional.

Main flow: review and save → save accounting details → add to monthly
draft → repeat for another invoice → download one workbook.
The user confirmed this flow with two synthetic invoices.
The batch checks a common accounting period and duplicates within the
current session. It does not query CONCAR. The list is lost when the
session ends or the server restarts.
The MVP uses synthetic invoices only. It does not import or approve
accounting entries. Saving a draft is not formal approval.

## Review the project

| Area | Main file |
| --- | --- |
| Discovery | [Discovery notes](research/discovery_notes.md) |
| Sector research | [Sector research](research/sector_research.md) |
| Opportunities and risks | [Risk notes](research/opportunities_risks.md) |
| Use case proposals | [Use cases](research/use_cases.md) |
| Data sources and limits | [Data sources](data/data_sources.md) |
| Dashboard | [Dashboard documentation](dashboard/dashboard_documentation.md) |
| Automation | [POC documentation](n8n/poc_documentation.md) |
| Workflow export | [n8n workflow](n8n/workflow.json) |
| Monitoring | [Monitoring notes](langsmith/monitoring_notes.md) |
| Development results | [Results](langsmith/development_results.md) |
| Cost assumptions | [Assumptions](cost_estimation/assumptions.md) |
| Budget and timeline | [Cost and timeline](cost_estimation/cost_timeline.md) |

## Round 2 deliverables

- [Use case definition](use_case_definition.md)
- [MVP documentation and run instructions](mvp_documentation.md)
- [ROI and risks](roi_risk_assessment.md)
- [Strategic plan](strategic_plan.md)

Run from the repository root:

```bash
python -m pip install -r requirements.txt
python -m streamlit run mvp/app.py --server.maxUploadSize 10
```

Configure the private webhook settings as described in the MVP guide.
OpenAI and LangSmith credentials remain in n8n.

## Dashboard

[Open the public dashboard](https://public.tableau.com/app/profile/sandra.obregon/viz/AAAInvoiceAssistant-Round1/AAAOverview)

Local workbook:
`dashboard/aaa_invoice_assistant_round1.twbx`

The dashboard separates business estimates from observed
synthetic development results.

![Dashboard overview](dashboard/evidence/dashboard_overview.png)

## Run the n8n POC

1. Import `n8n/workflow.json` into n8n.
2. Configure authorised OpenAI and LangSmith credentials privately.
3. Start a test execution.
4. Upload one synthetic image from `data/synthetic_peru/images/`.
5. Inspect the validation output in n8n.
6. Inspect the trace in the LangSmith EU project
   `aaa-invoice-extraction-round1`.

Follow `n8n/poc_documentation.md` for setup details and limits.

The workflow sends monitoring records through an HTTP node.
No separate Python extraction call is needed.

## Python utilities

Python 3.11 is used for the MVP and local data preparation.
Dependencies include Pillow, Streamlit, openpyxl and python-dotenv.

Run these commands from the repository root only when needed:

- Install dependencies: `python -m pip install -r requirements.txt`
- Regenerate development images: `python data/synthetic_peru/generate_invoices.py`
- Prepare dashboard data: `python dashboard/prepare_poc_data.py`

Changes to the generator may require new references and POC runs.
The dashboard script reads saved outputs and does not call an API.

## Observed development results

Ten synthetic development invoices were processed.

| Measure | Result |
| --- | ---: |
| Fields matching the reference | 106/110 |
| Documents with all 11 fields matching | 6/10 |
| Mean extraction and validation duration | 3.382 seconds |
| Automatically approved documents | 0/10 |
| LangSmith exports matching saved n8n outputs | 10/10 |

Four supplier IDs were extracted with 12 zeros instead of 11.
Validation flagged these length errors.

The missing date in PE-DEV-009 and the total difference of 0.01
in PE-DEV-010 were also flagged.

Review status does not mean every extraction was wrong.
Synthetic supplier IDs also trigger review alerts.

## Data and evidence

Three public synthetic invoice samples and reference files
were inspected. Their document hashes were verified.

Ten Peruvian synthetic examples were created for development.
They have simple, similar layouts and are not an unseen test set.

See [Data sources](data/data_sources.md) for attribution and limits.

Evidence folders:
- `dashboard/evidence/`
- `n8n/evidence/`
- `langsmith/evidence/`

No real client invoices are included.

Round 2 user checks confirmed document switching without old fields
or downloads, extraction of the next invoice, and a two-invoice monthly
draft download. These functional checks do not establish production
reliability, measured savings or real CONCAR import acceptance.

## Budget summary

Round 2 planning estimates:

- Implementation plus contingency: USD 1,440.
- Additional pilot support: USD 100.
- Total upfront amount used in ROI: USD 1,540.
- Monthly operating subtotal: USD 84.25.
- Two-month launch cost: USD 1,708.50, with no credited benefits.

The base case assumes a 39% gross entry reduction because AI extracts
fields instead of staff typing every value. From 88 entry hours/month,
this releases 34.32 gross hours. Deducting 4 additional handling hours
leaves 30.32 net hours/month, valued at USD 303.20 at USD 10/hour.
After USD 84.25 monthly operations, the monthly contribution is USD 218.95.

With USD 1,540 upfront, costs from month 1 and no credited benefits in
months 1–2, estimated capacity-value ROI is 18.86% at 12 months and
125.43% at 36 months. Break-even is approximately 9.80 months from
initiation, during month 10. These are assumptions, not measured returns.

The scenarios use 20%, 39% and 50% gross entry reductions, each with
4 additional handling hours/month. These hours cover incremental review,
correction, upload, exceptions and other extra handling, deducted once.
They are not measured. All human work must be included in the pilot.
Maintenance is already priced in monthly operations.

The 20% comparable full-process pilot target is a separate metric.
Capacity value is not payroll or cash savings. See the ROI assessment
for full calculations, excluded costs and limitations.
USD 25/hour is an academic consulting rate; USD 10/hour is the separate
illustrative staff rate. Neither is a verified actual cost.
Historical Round 1 cost records remain unchanged.

## Limits and next steps

The results do not prove performance on real client documents.
No time savings or business error reduction have been measured.

Recorded duration excludes scanning, upload and human review.

The synthetic MVP now exports reviewed drafts. The next stage is to
close pending tests and prepare a controlled pilot with full human-time
measurement. No real CONCAR import acceptance is claimed.

## Credentials

Configure service credentials privately in n8n.
Never commit secrets or a populated `.env` file.

`.env.example` contains non-secret configuration examples.
The n8n POC does not read the local `.env` file.

## Round 1 feedback

Round 1 feedback was received on 30 November 2026.

Decision: KEEP the industry and use case.

Round 2 focuses on extraction, validation, human review
and a draft Excel export for one AAA client in Peru.

SIRE matching remains a possible later extension.

See [Round 1 decision](feedback/round1_decision.md)
for the feedback summary, reasons and proposed MVP scope.

The final presentation is 10 minutes, including a 2–4 minute MVP demo.
A 2–5 minute backup recording remains pending. No separate POC demo
is planned for this unchanged use case.
