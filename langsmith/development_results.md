# Development Results

## Test scope

We tested 10 synthetic invoice images from Peru.
We compared 11 extracted fields per document with saved reference values.

These are development examples, not an unseen test set.
The images use a simple, similar layout.

## Observed results

- Evidence files available: 10 of 10.
- Matching fields: 106 of 110 (96.4%).
- Documents with all 11 fields matching: 6 of 10.
- Mean extraction and validation duration: 3.382 seconds.
- Automatically approved documents: 0.

## Extraction errors

For PE-DEV-001, PE-DEV-004, PE-DEV-006 and PE-DEV-007,
the model returned 12 zeros for the supplier ID.
The reference value contains 11 zeros.

The validation rules flagged all four length errors.

## Validation observations

- PE-DEV-009: the missing invoice date was flagged.
- PE-DEV-010: the total difference of 0.01 was flagged.
- All documents remained unapproved.
- Synthetic supplier IDs are not valid for import.

## Limits

These results do not prove performance on real client documents.
We have not measured time savings or a reduction in business errors.

The duration covers AI extraction and validation.
It excludes scanning, uploading, human review and accounting entry.

Human review is required before any accounting import.