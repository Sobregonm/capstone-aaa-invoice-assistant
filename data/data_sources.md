# Data Sources

## 1. Public synthetic invoice samples

Dataset: Invoice Extraction Benchmark v1
Author: InvoiceParser Pro

Source:
https://huggingface.co/datasets/drew-ipp/invoice-extraction-benchmark

Original repository:
https://github.com/DrewKraken/invoice-extraction-benchmark

Data licence: Creative Commons Attribution 4.0 (CC BY 4.0).

Three documents and their reference JSON files are stored in
data/public_samples/:

| Document | Format | Purpose |
|---|---|---|
| clean-us-clean-simple | PDF | Clear digital invoice |
| scan-fax-mild | PNG | Simulated fax scan |
| photo-defocus-blur-mild | JPG | Simulated photo with mild blur |

I manually compared the visible fields with the reference
answers. The three downloaded documents also passed SHA-256
verification against their reference files.

These checks confirm sample consistency and file integrity.
They do not measure AI extraction accuracy.

### Limitations

- The documents are synthetic and international.
- They do not represent AAA's actual invoices.
- Photo and scan damage is simulated.
- They do not validate Peruvian RUC, IGV or CONCAR import rules.
- The samples were inspected and must not be described as
  an unseen final test set.

## 2. Discovery estimates

Source: Sandra's description of the current process.

- 900 purchase documents per month.
- Four hours per working day for manual template entry.
- About 10% of documents have at least one error.
- Checking and correction times have not been measured separately.

These are reported estimates, not measured company records.
The assumption of 22 working days gives 88 hours per month
and approximately 5.9 minutes per document.

## 3. Planned Peruvian synthetic tests

Status: not created yet.

These documents will contain fictional data and will be clearly
labelled as synthetic. They will test the fields required by
the agreed purchase template.

## 4. Reporting rules

Keep public sample data, discovery estimates and simulated
scenarios clearly separated.

Do not present projected savings as measured improvements.
Do not include real client documents or personal data.