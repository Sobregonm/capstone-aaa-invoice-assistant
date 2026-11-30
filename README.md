# AAA Purchase Invoice Assistant

Round 1 capstone — Sandra Obregon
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

Round 1 demonstrates extraction, basic validation and monitoring.
Excel template export is proposed for the Round 2 MVP.
There is no automatic accounting import.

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

Python 3.11 is used for local data preparation.
The external dependency is Pillow.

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

## Budget summary

Planning estimates:
- Initial investment: USD 1,440.
- Monthly operating subtotal: USD 84.25.
- Partial pilot budget: USD 1,624.25.

USD 25/hour is an academic consulting rate assumption.
These figures are not actual bills or supplier quotes.

Scanning and review labour and other stated exclusions
are not included. See the cost documents for details.

## Limits and next steps

The results do not prove performance on real client documents.
No time savings or business error reduction have been measured.

Recorded duration excludes scanning, upload and human review.

The next stage is to improve reliability, build a reviewed
Excel export and prepare a controlled pilot.

## Credentials

Configure service credentials privately in n8n.
Never commit secrets or a populated `.env` file.

`.env.example` contains non-secret configuration examples.
The n8n POC does not read the local `.env` file.

## Round 1 feedback

Round 1 feedback was received on 30 November 2026.

Decision: KEEP the industry and use case.

Round 2 will focus on extraction, validation, human review
and a draft Excel export for one AAA client in Peru.

SIRE matching remains a possible later extension.

See [Round 1 decision](feedback/round1_decision.md)
for the feedback summary, reasons and proposed MVP scope.

Round 2 and a working MVP are required.