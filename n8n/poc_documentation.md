# Purchase Invoice Extraction POC

## Business problem

AAA is a consulting company in Peru with 25 employees.

For one client, an assistant receives purchase documents on paper.
The assistant copies invoice data into an Excel template, checks it
and uploads it in a batch to CONCAR.

Reported estimates are 900 documents per month and four hours
per working day spent filling the template. Around 10% of documents
have at least one error. These figures have not been independently
measured.

## Purpose

This POC tests whether AI can extract visible invoice fields
from an image and flag basic issues before human review.

It does not create a final accounting entry or upload to CONCAR.

## Workflow

1. On form submission: receive one synthetic invoice image.
2. Prepare monitoring: record the filename and start time.
3. Analyze image: extract invoice fields with OpenAI.
4. Code in JavaScript: parse the response and run basic checks.
5. Log to LangSmith: send the result and monitoring metadata.

The model used in the observed runs was
`gpt-4o-mini-2024-07-18`.

## Setup

1. Import `n8n/workflow.json` into n8n.
2. Select an authorised OpenAI credential in the image node.
3. Select a LangSmith Header Auth credential in the HTTP node.
   The header name is `x-api-key`.
4. Confirm the LangSmith endpoint:
   `https://eu.api.smith.langchain.com/runs`
5. Confirm the project name:
   `aaa-invoice-extraction-round1`.

Credentials must be configured privately in n8n.
They are not included in the repository.

## Run the demo

1. Start a test execution of the workflow.
2. Open the test form.
3. Upload one image from `data/synthetic_peru/images/`.
4. Submit the form.
5. Open the validation node to inspect the extracted fields
   and alerts.
6. Open LangSmith to inspect the recorded trace.

Use synthetic documents only for this demo.
The form confirms submission; inspect n8n for the validation result.

## Implemented checks

- Required fields are present.
- Supplier ID contains exactly 11 digits.
- The all-zero synthetic supplier ID is flagged.
- Currency is PEN or USD.
- Required monetary amounts have a supported format.
- Taxable base plus IGV matches the printed total.

Amounts are compared using integer cents.
A difference of 0.01 is flagged.

These checks do not confirm that a supplier ID is legally valid.

## Human review

Every tested document remained unapproved.

The assistant must check extracted values against the document.
Expense accounts and cost centres require human input.
Accounting sequence numbers are outside this POC.

## Evidence and results

Ten synthetic development images were processed.

- Matching fields: 106 of 110.
- Documents with all 11 fields matching: 6 of 10.
- Mean extraction and validation duration: 3.382 seconds.
- Automatically approved documents: 0.

Four supplier IDs were extracted with 12 zeros instead of 11.
The rules flagged these length errors.

The missing date in PE-DEV-009 and the total difference
in PE-DEV-010 were also flagged.

Ten LangSmith exports were checked against the saved n8n outputs.
All ten matched, with no duplicate run IDs.

See `langsmith/development_results.md` and
`langsmith/evidence/`.

## Limits

The images are simple synthetic development examples with
similar layouts. They are not an unseen test set.

This POC does not:
- Validate actual calendar dates or IGV calculations.
- Detect duplicate invoices.
- Handle credit notes or detracciones.
- Compare records with SIRE.
- Fill or export the accounting Excel template.
- Upload entries to CONCAR.
- Measure scanning effort, human review time or business savings.

The recorded duration covers extraction and validation only.
Failures before the logging step may not appear in LangSmith.

## Proposed next step

Test more varied documents and image quality.
Measure the full process, including scanning and human review.
Build a reviewed Excel export for a small pilot before considering
production use.