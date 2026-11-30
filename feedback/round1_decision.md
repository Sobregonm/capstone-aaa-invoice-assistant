# Round 1 Decision

Decision date: 30 November 2026.

## Feedback summary

- The research describes a clear business problem and separates
  reported estimates from measured results. More sector sources
  would strengthen the context.
- The dashboard is clear for a CEO. A simple chart per invoice
  would make the extraction results easier to understand.
- The POC works and the monitoring evidence is traceable.
  The development sample needs more layouts and image conditions.
- Cost assumptions and pilot criteria are clear. Scanning and
  human review time still need to be measured and priced.
- Supplier ID checks and IGV validation should be improved.
  SIRE matching is a possible future independent check.

## Decision

KEEP the industry and use case.

- Company: AAA.
- Country: Peru.
- Sector: business consulting and accounting services.
- Company size: 25 employees.
- Initial scope: purchase invoices for one client.

## Why

The feedback supports the business problem and the current direction.

The POC shows that extraction and basic validation can run,
but it does not prove production reliability or time savings.

The next step is to improve testing and build a small working MVP.
A change of industry or use case is not needed at this stage.

## Round 2 MVP scope

The core capability is to turn an invoice image into a reviewed
draft Excel file for the agreed purchase template.

The MVP will:
- Extract visible fields.
- Run deterministic validation checks.
- Allow an assistant to correct and complete the data.
- Require recorded human approval before export.
- Export a draft Excel file.

Expense account and cost centre decisions remain with the assistant.
Accounting sequence numbers must use the accounting period and
a last-used number confirmed by the assistant.

## POC improvements

- Add more varied synthetic layouts and image quality.
- Use varied synthetic supplier IDs, clearly marked as test data.
- Separate development examples from the final evaluation set.
- Improve supplier ID validation and IGV checks.
- Add error handling and estimated cost per run to monitoring.
- Add a simple per-invoice chart to the dashboard.

These are planned improvements, not completed results.

## Outside the initial MVP

- Automatic SIRE matching.
- Automatic CONCAR upload.
- Credit notes and detracciones.
- Automatic expense account or cost centre decisions.

SIRE matching remains a possible later extension.
It will not block delivery of the core MVP.

## Compliance, ROI and strategy priorities

- Assess legal applicability based on purpose, data flows and use.
- Document personal data, access, retention and service providers.
- Measure scanning, review and correction time.
- Refine costs and calculate ROI using explicit assumptions.
- Define a controlled pilot before full deployment.

## Main delivery risks

The main risks are an unfinished Excel export, weak evidence
for time savings and an incomplete compliance assessment.

Keep one client and one document type in scope.
Build the review and export capability early.
Do not claim savings or compliance that have not been demonstrated.