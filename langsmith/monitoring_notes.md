# LangSmith Monitoring Sample

## Setup

The n8n workflow sends completed extraction and validation
results to LangSmith through an HTTP Request node.

Region: EU
Project: aaa-invoice-extraction-round1
Endpoint: https://eu.api.smith.langchain.com/runs

Authentication uses an n8n Header Auth credential.
No API key is included in the workflow code.

## Workflow

Form submission → Prepare monitoring → OpenAI image analysis
→ JavaScript validation → Log to LangSmith

Monitoring does not make a second OpenAI call.

## Recorded information

- Input filename and extraction prompt.
- Extracted fields, validation alerts and review status.
- OpenAI model and response ID.
- n8n execution ID.
- Start and finish times.
- Input, output and total tokens in metadata.
- Synthetic data label.

Invoice images are not sent to LangSmith.

## First verified monitored execution

Document: PE-DEV-001.png
n8n execution ID: 3944
Model: gpt-4o-mini-2024-07-18

| Metric | Observed value |
|---|---|
| Latency | 3.33 seconds |
| Input tokens | 25,782 |
| Output tokens | 119 |
| Total tokens | 25,901 |
| Review status | REVIEW_REQUIRED |
| Approved | false |

The model returned a supplier ID with 12 digits instead of
the 11 digits printed in the synthetic document.
The validation rule detected the incorrect length.
The printed monetary values were extracted correctly.

## What this shows

Staff can inspect the prompt, extracted values and alerts.
A completed API call does not guarantee correct extraction.
Human review remains necessary.

## Limits

- The first execution above is a historical example.
  The ten-document development batch is documented below.
- This small development sample does not establish performance
  on real client documents.
- Latency covers extraction plus validation only.
- Mobile capture, upload and human review time are excluded.
- Tokens are stored in metadata, not native token metrics.
- Automatic cost tracking is not configured.
- The image is identified by filename; it is not stored in the trace.
- Failures before the logging node are not covered by this setup.

## Evidence

Screenshots are stored in langsmith/evidence/.
The workflow configuration is stored in n8n/workflow.json.

## Verified development batch — 29 November 2026

We confirmed that all 10 development documents appear in LangSmith.

We downloaded one trace export per document, from PE-DEV-001
to PE-DEV-010.

A local check confirmed:
- 10 of 10 exports match their document filenames.
- Extracted values, alerts, status, total difference and approval
  match the saved n8n outputs.
- No duplicate run IDs were found.

Evidence is stored in `langsmith/evidence/`:
- `PE-DEV-001-langsmith-trace.json` to
  `PE-DEV-010-langsmith-trace.json`.
- Matching `PE-DEV-XXX-monitored-validation.json` files.
- Screenshots of the LangSmith interface.

The trace exports include inputs, outputs and model metadata.
The n8n evidence files include start and finish timestamps.
Invoice images are not included in the LangSmith logs.

Detailed results and limits are in `development_results.md`.
These synthetic development results do not prove performance
or time savings on real client documents.