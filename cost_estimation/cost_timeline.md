# Cost and Timeline Estimate

## Scope

This estimate covers a small MVP and pilot preparation for
one AAA client.

The proposed MVP extracts standard purchase invoice data,
runs basic checks and creates an Excel export after human review.

It excludes automatic CONCAR uploads, SIRE integration,
credit notes and detracciones.

These figures are planning estimates, not actual costs or quotes.
See `assumptions.md` for sources and exclusions.

## Initial investment

The consulting rate is USD 25/hour, an academic assumption.

| Activity | Hours | Cost USD |
| --- | ---: | ---: |
| Confirm requirements and measure the manual baseline | 6 | 150 |
| Improve extraction, validation and error handling | 10 | 250 |
| Build human review and Excel export | 12 | 300 |
| Test varied documents and check export compatibility | 8 | 200 |
| Review data handling and access arrangements | 4 | 100 |
| Prepare documentation, training and pilot setup | 8 | 200 |
| Total estimated work | 48 | 1,200 |
| Contingency: 20% | 9.6 | 240 |
| Initial budget | 57.6 | 1,440 |

The data handling review is an initial project task.
It does not replace specialist legal advice or a full security audit.

## Monthly API estimate

Representative development usage per invoice:
- Input: 25,782 tokens.
- Output: 119 tokens.

GPT-4o mini rates:
- USD 0.15 per million input tokens.
- USD 0.60 per million output tokens.

Estimated cost per call:

(25,782 × 0.15 + 119 × 0.60) / 1,000,000
= USD 0.0039387

For 900 invoices:

900 × 0.0039387 = USD 3.54

With a 20% allowance for extra calls:

900 × 1.20 × 0.0039387 = USD 4.25

This is a projection using representative development usage.
Real document size, output length and retries may change the cost.
It is not the measured total cost of the development batch.

## Monthly operating budget

| Item | Monthly USD |
| --- | ---: |
| OpenAI extraction, including extra-call allowance | 4.25 |
| n8n planning allowance | 30.00 |
| LangSmith Developer within included base-trace allowance | 0.00 |
| Maintenance: 2 hours × USD 25 | 50.00 |
| Estimated monthly subtotal | 84.25 |

The n8n allowance is not a supplier quote.
Confirm currency, billing period and any annual payment commitment.

This subtotal excludes scanning and review labour, taxes,
additional storage, new equipment and specialist services.
It is not the full cost of running the accounting process.

## Proposed timeline

| Phase | Timing | Main output |
| --- | --- | --- |
| Discovery and baseline | Week 1 | Confirm scope, template and manual timings |
| MVP development | Week 2 | Extraction, checks, review and Excel export |
| Testing and preparation | Week 3 | Compatibility checks, documentation and training |
| Controlled pilot | Weeks 4–5 | Up to 100 authorised invoices with human review |
| Decision gate | End of Week 5 | Continue, improve or stop |

The 48 work hours are spread across three preparation weeks.
Calendar timing depends on staff availability and access approval.

The pilot must not use real documents until data handling
and access arrangements are approved.

## Pilot decision criteria

Proposed targets, not achieved results:

- At least 95% exact match across agreed extracted fields,
  measured before human corrections on a separate evaluation set.
- Every exported row has recorded human approval.
- No unapproved accounting import.
- At least 20% lower active handling time for comparable tasks,
  including scanning, review and correction.
- Export format accepted in a controlled CONCAR import test.

The pilot can start with fewer documents and stop if critical
issues appear. A small pilot does not prove long-term reliability.

## Pilot support allowance

Allow four additional consulting hours for pilot support
and the final review: USD 100.

This is separate from the initial investment and routine
monthly maintenance.

Initial investment + one month of operating budget
+ pilot support:

USD 1,440 + USD 84.25 + USD 100 = USD 1,624.25

This remains a partial budget because client scanning and
review labour and other stated exclusions are not priced.

## Business value and uncertainty

The reported 88 monthly hours show why this task is worth studying.
They are not hours already saved.

The pilot must measure the full process and confirm whether
the solution creates useful capacity at an acceptable cost.

A full deployment budget and detailed ROI analysis will follow
in Round 2.