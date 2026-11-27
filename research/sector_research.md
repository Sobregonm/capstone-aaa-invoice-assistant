# Sector Research — AAA

## 1. Company profile

AAA is a business consulting company in Peru with 25 employees,
including the CEO. This project focuses on its accounting service
for one client.

For this capstone, AAA is a small company under the course's
employee-based classification. This is not a legal classification
of the company in Peru.

The proposed tool supports assistants who prepare purchase
records and the manager who supervises their work.

## 2. Sector context

Peruvian accounting services operate in an environment that
includes electronic payment documents and printed documents.

SUNAT's electronic invoicing tools support structured data
and can generate a PDF for a printed representation [1].

For the selected client, all purchase documents are currently
delivered on paper. Mobile capture is therefore part of the
proposed workflow.

Other AAA clients provide a mix of paper and scanned documents,
or only scanned documents. These other clients are outside
the initial scope.

A scanned document is different from structured electronic
data such as XML. Access to original structured files has not
been confirmed for the selected client.

The OECD identifies SME digitalisation as a policy area in Peru
and recommends a dedicated SME digitalisation strategy [2].
This gives general context, but does not prove AAA's workload
or the benefits of this solution.

## 3. Specific problem found in discovery

According to the AI ​​consultancy:
- One client delivers paper purchase documents.
- An assistant processes about 900 documents per month.
- Manual template entry takes about four hours per working day.
- About 10% of documents have at least one error.
- Common issues include rounding and IGV percentages.
- SIRE comparisons take place before and after CONCAR upload.

These figures are reported estimates, not independently
measured company records or sector averages.

With an assumption of 22 working days, template entry takes
88 hours per month, or about 5.9 minutes per document.
Separate checking and correction times remain unknown.

## 4. Why this use case fits the company

The proposed solution prepares draft purchase data from
digitalised invoices and keeps human review.

It starts with one client and uses the existing Excel template.
It does not require direct integration with CONCAR.

AI helps read variable invoice layouts. Deterministic rules
handle numbering, currency mapping and numerical checks.

This is a proposed design. Its accuracy, cost and time savings
must be tested.

## 5. Data selected

Public dataset: Invoice Extraction Benchmark v1 [3].

Three public synthetic samples and their reference JSON files
are stored in data/public_samples/.

They cover a clear PDF, a simulated scan and a simulated photo.
Sandra checked their visible fields against the references.
All three documents passed SHA-256 verification.

The samples support initial extraction tests, but do not
represent Peruvian invoices or AAA's actual workload.
Specific Peruvian tests will use labelled synthetic documents.

See data/data_sources.md for attribution and limitations.

## 6. Alternatives and pilot questions

Before implementation, compare:
- Checking whether original structured electronic documents could become available in a future workflow.
- Using existing accounting import or extraction features.
- Using AI extraction when image-based input is necessary.

Pilot questions:
- Is mobile capture practical for the monthly volume?
- Does capture plus review take less time than manual entry?
- Which fields need human correction?
- Can the exported file be imported correctly?
- Do the benefits justify the complete operating cost?

## Sources

[1] SUNAT — Sistema de Emisión Facturador SUNAT
https://cpe.sunat.gob.pe/sistema_emision/facturador_sunat

[2] OECD/CAF/SELA — SME Policy Index:
Latin America and the Caribbean 2024, Peru
https://www.oecd.org/en/publications/sme-policy-index-latin-america-and-the-caribbean-2024_ba028c1d-en/full-report/component-25.html

[3] InvoiceParser Pro — Invoice Extraction Benchmark v1
https://github.com/DrewKraken/invoice-extraction-benchmark

Sources reviewed: 27 November 2026.