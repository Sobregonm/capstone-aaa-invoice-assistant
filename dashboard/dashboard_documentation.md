# Dashboard Documentation

## Purpose and audience

This dashboard helps AAA's CEO understand the manual workload
and the early results of the invoice extraction POC.

AAA is a business consulting company in Peru with 25 employees.
The initial use case covers purchase invoices for one client.

## Open the dashboard

Public dashboard:
https://public.tableau.com/app/profile/sandra.obregon/viz/AAAInvoiceAssistant-Round1/AAAOverview

Local workbook:
`aaa_invoice_assistant_round1.twbx`

Open the workbook with Tableau Public or Tableau Desktop.
Select the `AAA Overview` dashboard.

Screenshot:
`evidence/dashboard_overview.png`

## Data sources

### Current process

`data/business_baseline.csv` contains three summary metrics
based on discovery estimates.

These figures are not independently measured:
- 900 documents per month.
- Four hours per working day filling the template.
- Around 10% of documents have at least one error.

We assume 22 working days per month to calculate 88 hours.
The estimate of 90 documents with errors is 900 multiplied by 10%.

### POC results

`data/poc_results.csv` contains ten synthetic development results.
It is generated from saved n8n outputs by `prepare_poc_data.py`.

The business estimates and POC results are separate data sources.
They are not joined.

## Metrics and business meaning

| Metric | Value | Why it matters |
| --- | --- | --- |
| Monthly documents | 900 | Shows the reported workload |
| Monthly template entry hours | 88 | Shows estimated time spent copying data |
| Monthly documents with errors | 90 | Shows estimated exposure to errors |
| Synthetic invoices processed | 10 | Makes the small sample size clear |
| Complete field match | 6/10 | Shows how many documents match all 11 reference fields |
| Average processing time | 3.382 seconds | Shows extraction and validation duration |
| Human review required | 10/10 | Makes the review requirement visible |

## How to read it

Read the current process section first, then the POC section.

The dashboard uses seven metric cards with plain language.
It has no document filters. The fractions refer to the fixed
ten-document development batch.

The decimal separator may change with the viewer's locale.
3.382 seconds and 3,382 seconds represent the same duration here.

## Calculations

- Monthly hours: 4 hours × 22 working days.
- Documents with errors: 900 × 10%.
- Sample size: distinct count of document IDs.
- Complete field match: sum of `all_fields_match`, out of 10.
- Average duration: average of `duration_seconds`.
- Human review: sum of `review_required`, out of 10.

## Findings and limits

Four invoices had a supplier ID extraction error.
The validation rules flagged their incorrect ID length.

All documents remained unapproved. Review status does not mean
that every extraction was incorrect. Synthetic supplier IDs
also trigger a review alert.

The development images have simple, similar layouts.
They are not an unseen test set or real client invoices.

Processing duration excludes scanning, uploading, human review
and accounting entry. No time savings or reduction in business
errors have been measured.

The proposed next step is to prepare a small pilot with human review.

## Refresh the POC data

From the repository root, run:

`python dashboard/prepare_poc_data.py`

Refresh the Tableau data source, check the values and republish.
If the batch size changes, update the fixed denominators,
sample labels and documentation.