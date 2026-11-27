# Proposed AI Use Cases

## Company context

AAA is a small business consulting company in Peru with
25 employees. This proposal focuses on its accounting service.

The first scope covers one client. A small pilot will help
validate value before expanding to other clients.

## 1. Purchase invoice extraction — selected

### Problem

An assistant manually copies data from paper purchase invoices
into an Excel template before uploading it to CONCAR.

Sandra reports about 900 documents per month and four hours
of daily template entry. These are discovery estimates.

### Proposed solution

The assistant photographs or scans an invoice and uploads it.
AI extracts the visible fields into structured draft data.

Rules fill known internal values and flag missing fields,
possible duplicates and inconsistent amounts.

The assistant reviews the result, completes the expense account
and cost centre, and approves the data before export.

### Why AI is useful

Invoice layouts vary. AI can help locate and interpret fields
in document images. Fixed rules handle numbering, account
mapping and numerical checks.

### Why it fits AAA

It supports an existing Excel workflow and starts with one
client. Direct integration with CONCAR is not required.

### Evidence to collect

- Field accuracy against manually checked reference values.
- Documents requiring correction or a new image.
- Capture, extraction, review and correction time.
- Cost per extraction.

### Limits

The initial scope covers standard purchase invoices.
Detracción and credit notes require manual handling.
No automatic accounting decisions or system uploads.

## 2. Review support for SIRE differences — future option

### Problem

The assistant uses Excel formulas to compare records before
and after uploading to CONCAR, then investigates differences.

### Proposed solution

Deterministic rules match records and calculate differences.
AI could draft a plain-language explanation of each detected
difference using only the comparison results.

The assistant decides what to correct.

### Why it fits AAA

It builds on existing CSV and report exports.

### Limits

Matching and arithmetic do not require an LLM.
AI explanations must not invent causes or tax advice.
This use case is outside the initial build.

## 3. Monthly client summary — future option

### Problem to validate

The manager may need time to turn reviewed accounting results
into a clear monthly client summary.

This need and its current workload are not confirmed yet.

### Proposed solution

AI drafts a short summary from approved figures and review
notes. Each numerical claim links to its source.

The manager reviews and approves the summary before delivery.

### Why it fits AAA

It could add analysis to the existing service without
automatically sending advice to clients.

### Limits

No unsupported financial conclusions, forecasts or tax advice.
Further discovery is required before implementation.

## Selection

Use case 1 is selected because its workflow and manual task
have been described in discovery.

Use cases 2 and 3 are proposals, not implemented features.
Actual benefits will be measured during testing and a pilot.