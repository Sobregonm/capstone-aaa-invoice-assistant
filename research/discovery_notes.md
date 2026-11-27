# AAA — Discovery Notes

## Company and scope

AAA is a business consulting company in Peru with 25 employees,
including the CEO. This project focuses on its accounting service
for one client.


## Current process

1. The client delivers paper purchase documents.
2. An assistant reads them and manually fills an Excel template.
3. The assistant compares the template with a SIRE CSV using
   Excel formulas, document by document.
4. The assistant corrects differences and uploads the template
   to CONCAR in a batch.
5. After uploading, the assistant compares the CONCAR report
   with the SIRE CSV and reviews remaining differences.

## Reported baseline

These figures were provided by client during discovery.
They are estimates, not independently measured results.

| Metric | Reported value |
|---|---|
| Monthly volume | About 900 purchase documents |
| Working schedule | 8 hours per day, Monday to Friday |
| Manual template entry | About 4 hours per working day |
| Documents with at least one error | About 10%, or 90 per month |
| Error detection | Before and after uploading |

The four hours cover template entry only.
Separate checking and correction times have not been measured.

Using an assumption of 22 working days per month:
- Template entry takes 88 hours per month.
- Average entry time is about 5.9 minutes per document.

Common errors include rounding differences, sometimes 0.01,
and incorrect IGV percentages. Invoice numbers, supplier
identification and dates are less frequent issues.

## Confirmed internal rules

- Purchase subledger code: 11.
- Voucher number: accounting month plus a four-digit sequence.
- The accounting period is independent of the invoice issue date.
- The assistant checks the last number used in CONCAR.
- Example: after 110045, the next number is 110046.
- Payable account for soles: 421201.
- Payable account for US dollars: 421202.
- The expense account depends on the invoice content.
- The cost centre depends on the requesting department.
- The assistant manually completes the expense account and cost centre.

These rules describe this client. They are not universal rules.

## Proposed solution

The assistant photographs or scans paper invoices with a mobile
phone, including the option of scanning through Google Drive.

AI extracts invoice fields and prepares draft data.
Rules fill known internal fields and flag possible errors.
The assistant reviews the data before export and upload.

One image contains one invoice. Pages belonging to the same
invoice must stay together.

## Initial scope limits

The initial demo focuses on standard purchase invoices.
Documents with detracción or credit notes require manual handling.

Direct uploads to CONCAR, automatic SIRE reconciliation and
automatic Google Drive integration are outside the initial scope.

## Evidence and open points

- Three public synthetic documents were manually checked
  against their reference JSON files.
- No AI extraction results or time savings have been measured.
- Public international samples do not validate Peruvian tax fields.
- Specific Peruvian tests will use clearly labelled synthetic data.
- No real client invoices or personal data will be used.
- Legal applicability and compliance analysis remain pending.