# AAA Purchase Invoice Assistant — ROI and Risk Assessment

Author: Sandra Obregon.
Planning date: 1 December 2026.
Currency: USD.

## Decision summary

No time savings or payroll savings have been measured.

This model values possible staff capacity released under three
illustrative scenarios. It supports a controlled pilot decision,
not a claim of proven production profitability.

At an illustrative loaded staff cost of USD 10/hour, the base scenario
gives ROI of 18.86% at 12 months and 125.43% at 36 months.
Approximate break-even is 9.80 months from project initiation
(the first positive full month is month 10).

These returns depend on unmeasured time assumptions and exclude some costs.
Full deployment
is not justified by this model alone. The pilot must measure handling
time, actual costs and the useful value of released capacity.

## Assumptions and evidence

| Input | Value | Basis and limitation |
| --- | --- | --- |
| Monthly documents | 900 | Reported estimate for one client; eligibility and adoption not verified |
| Working days | 22/month | Planning assumption |
| Manual template entry | 88 hours/month | Reported 4 hours/day times 22; excludes scanning and other tasks |
| Documents with errors | Around 10% | Reported estimate; correction cost not measured |
| Consulting rate | USD 25/hour | Academic assumption; not staff cost |
| Loaded staff cost | USD 10/hour | User accepted as illustrative; salary and employer charges not verified |
| Implementation | 48 hours | Planning estimate, not actual time tracking |
| Contingency | 20% | USD 240 one-time allowance |
| Pilot support | 4 hours at USD 25 | USD 100 one-time allowance |
| Monthly operations | USD 84.25 | Partial subtotal below |
| Launch period | Months 1–2 | Costs incurred; no benefits credited |
| Benefit period | Months 3–12 or 3–36 | Constant illustrative benefit after launch |
| Volume coverage | All 900 documents/month | Scenario assumption; adjust for actual eligibility and adoption |
| Discounting, inflation and taxes | Not modelled | Undiscounted ROI, not NPV or a tax forecast |

The USD 10 staff rate and USD 25 consulting rate are different inputs.

Released capacity is not cash saved unless management can demonstrate
an actual reduction in expenditure or another cash benefit.

## Upfront costs

| Item | USD |
| --- | ---: |
| Implementation: 48 hours times USD 25 | 1,200.00 |
| Implementation contingency: 20% | 240.00 |
| Initial implementation budget | 1,440.00 |
| Additional pilot support | 100.00 |
| One-time cost used in ROI | 1,540.00 |

The original 48-hour allocation is:

- Requirements and baseline: 6 hours.
- Extraction and validation: 10 hours.
- Review and export: 12 hours.
- Testing: 8 hours.
- Data handling: 4 hours.
- Documentation, training and setup: 8 hours.

These are planning estimates, not bills for completed work.
The data-handling task does not replace specialist legal advice
or a security audit.

## Monthly operating costs

| Item | Monthly USD | Basis |
| --- | ---: | --- |
| OpenAI extraction | 4.25 | Representative tokens, 900 documents and 20% extra calls |
| n8n | 30.00 | Planning allowance; not a quoted USD plan or currency conversion |
| LangSmith | 0.00 | Within assumed included developer usage; confirm seats and retention |
| Maintenance | 50.00 | 2 hours times USD 25 |
| Operating subtotal | 84.25 | Exclusions listed below |

## API calculation

Representative development usage:

- Input tokens: 25,782.
- Output tokens: 119.

GPT-4o mini rates used:

- USD 0.15 per million input tokens.
- USD 0.60 per million output tokens.

Cost per call:

(25,782 × 0.15 + 119 × 0.60) / 1,000,000
= USD 0.0039387

Monthly API allowance:

900 × 1.20 × 0.0039387
= USD 4.253796
= USD 4.25 rounded

The 20% extra-call allowance is not a measured retry rate.

This is a projection from representative usage, not the measured
development bill. Images, outputs, retries, model availability and
prices can change the cost.

The original partial pilot budget remains:

1,440 + 84.25 + 100 = USD 1,624.25

It includes one operating month.

The two-month launch used in this ROI model costs:

1,540 + 2 × 84.25 = USD 1,708.50

These amounts cover different periods and must not be added together.

## Quantified capacity scenarios

Do not compare 88 staff hours with API latency.
The observed 3.382-second average covers extraction and validation only.

The model assumes a reduction in entry time, then deducts extra
assisted-process effort for review, correction, upload or additional
scanning above work already needed manually.

These are combined illustrative allowances, not measured components.
Do not deduct the same review effort twice.

Net hours released =
88 × assumed entry reduction − extra assisted-process hours

Monthly capacity value =
net hours released × USD 10

| Scenario | Entry reduction | Gross hours released | Extra assisted hours | Net hours/month | Capacity value/month USD |
| --- | ---: | ---: | ---: | ---: | ---: |
| Conservative | 20% | 17.60 | 4.00 | 13.60 | 136.00 |
| Base | 39% | 34.32 | 4.00 | 30.32 | 303.20 |
| Optimistic | 50% | 44.00 | 4.00 | 40.00 | 400.00 |

The base case assumes a 39% gross reduction in manual template entry.
AI extracts invoice fields, so staff review and correct values instead
of typing every field manually. This explains the expected saving,
but does not prove the percentage. The 39% is a planning assumption,
not a measured result.

The model deducts 4 additional staff hours/month for review, correction,
upload, exceptions and any extra scanning or export work above the manual
baseline. These hours are deducted once, after the gross entry saving.
The allowance is not measured and must be increased if full incremental
handling takes longer. Existing work that is identical in both processes
cancels in the comparison; it must still be timed in the pilot.
Technical maintenance is already priced in the USD 84.25 monthly cost
and must not be charged a second time through this staff allowance.

The conservative 20% retains the former base assumption. The optimistic
50% replaces the former 35%, which is below the new base. All scenarios
use the same 4-hour allowance to isolate the effect of entry reduction.

These entry reductions are not the pilot's full-process target.
The full baseline includes additional tasks still to be measured.

No value is assigned to fewer errors, better tax outcomes or new sales
because those effects have not been measured.

## ROI at 12 and 36 months

Time starts at project initiation.

Costs apply throughout the horizon.
Benefits start in month 3.

Implementation and maintenance cover the modelled technical labour.
Extra user handling is deducted from released hours.

Total cost(N) = 1,540 + N × 84.25

Total benefit(N) = (N − 2) × monthly capacity value

Net benefit = total benefit − total cost

ROI = (net benefit / total cost) × 100

| Horizon | Scenario | Benefit USD | Total cost USD | Net benefit USD | ROI |
| --- | --- | ---: | ---: | ---: | ---: |
| 12 months | Conservative | 1,360.00 | 2,551.00 | -1,191.00 | -46.69% |
| 12 months | Base | 3,032.00 | 2,551.00 | 481.00 | 18.86% |
| 12 months | Optimistic | 4,000.00 | 2,551.00 | 1,449.00 | 56.80% |
| 36 months | Conservative | 4,624.00 | 4,573.00 | 51.00 | 1.12% |
| 36 months | Base | 10,308.80 | 4,573.00 | 5,735.80 | 125.43% |
| 36 months | Optimistic | 13,600.00 | 4,573.00 | 9,027.00 | 197.40% |

These are capacity-value ROI scenarios, not cash-return forecasts.

Cash ROI cannot be established without an identified cash benefit.
No measured investment return is claimed.

## Break-even and sensitivity

Monthly capacity value minus operating cost:

- Conservative: USD 51.75.
- Base: USD 218.95.
- Optimistic: USD 315.75.

For a positive monthly contribution, approximate break-even from
project initiation is:

2 + (1,540 + 2 × 84.25) /
(monthly capacity value − 84.25)

Results:

- Conservative: approximately 35.01 months; first positive full month 36.
- Base: approximately 9.80 months; first positive full month 10.
- Optimistic: approximately 7.41 months; first positive full month 8.

At USD 10/hour, 8.425 net hours/month are needed just to cover
monthly operating costs.

Recovering all modelled costs by month 12 requires 25.51 net
hours/month during the 10 benefit months.

Recovering all modelled costs by month 36 requires about 13.45 net
hours/month during the 34 benefit months.

The base case has USD 481.00 surplus at 12 months and USD 5,735.80
at 36 months. Additional costs or lower realised savings reduce these
margins. Positive modelled ROI does not establish actual savings.

Lower adoption or eligibility reduces value while fixed costs may
remain unchanged. Recalculate costs and hours at actual eligible volume.

## Monthly draft scope and ROI

The MVP now combines individually reviewed invoices into a temporary
monthly workbook. The user confirmed the two-invoice flow. This is
functional evidence only; no time saving has been measured.

The 39% gross entry assumption, 4 extra handling hours, USD 1,540 upfront,
USD 84.25 monthly costs and two initial months without benefits are
unchanged. Adding, inspecting, correcting or rebuilding the batch must
be included in full human-time measurement. Session loss can add rework.
No additional financial benefit is assigned to the new batch feature.

## Costs not yet fully priced

- Production hosting and authentication.
- Backup and storage.
- Specialist legal and security work.
- Taxes and exchange-rate changes.
- Software plan changes.
- Client supervisor time.
- New equipment.
- Retraining and incident response.

Existing scanning is not treated as a new cost. Additional scanning
or upload effort must enter the paired time comparison.

This partial model is not a spending approval.

Before real-data use, agree actual staff rates, service terms,
baseline tasks and all material costs. Replace effort assumptions
with measurements and compare with simpler alternatives.

## Risk scoring

Likelihood:
1 rare, 2 unlikely, 3 possible, 4 likely, 5 very likely.

Impact:
1 minor, 2 limited, 3 material rework,
4 serious effect, 5 severe effect.

Score = likelihood × impact.

These are planning judgements for intended real-data use,
not measured probabilities. Synthetic-only use reduces actual exposure.

## Risk matrix

| ID | Category | Risk | L | I | Score | Mitigation | Owner | Current evidence or gap |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | --- |
| R1 | Technical | Wrong supplier ID, number or date reaches accounting preparation | 4 | 4 | 16 | Compare with image; strengthen critical-field tests; no automatic import | Supervisor / developer | Four supplier ID errors in Round 1; no SUNAT check |
| R2 | Technical / financial | Incorrect IGV or totals appear acceptable | 3 | 4 | 12 | Add rate-to-amount checks and tax cases; review exceptions | Accounting supervisor | Total check exists; rate consistency incomplete |
| R3 | Privacy / regulatory | Real documents or secrets are exposed | 3 | 5 | 15 | Synthetic demo; private credentials; minimise logs; approve access, retention and contracts | Technical owner / privacy adviser | Headers removed downstream; wider controls need review |
| R4 | Regulatory | Compliance or tax validity is assumed without assessment | 3 | 4 | 12 | Assess jurisdiction, roles, purpose and contracts before real data | Management / legal adviser | Compliance assessment and deployment approval pending |
| R5 | Operational / ethical | Staff treat AI or a saved draft as formal approval | 4 | 4 | 16 | Label drafts; preserve originals; train users; durable approval before import | Accounting supervisor | Warnings exist; no formal approval log |
| R6 | Technical / operational | Wrong mapping, currency, stale state or period creates a bad export | 3 | 4 | 12 | Bind image/response; test switching, USD and invalid inputs; controlled acceptance | Developer / supervisor | User confirmed document switching and two-invoice monthly draft; simulated PEN/USD mapping passed; broader tests pending |
| R7 | Operational | Outage, timeout or test-webhook expiry blocks work | 3 | 3 | 9 | Clear errors; check executions before retry; manual fallback and backup recording | Technical owner | Simulations passed; test listener remains a limitation |
| R8 | Financial | Extra review costs remove expected value | 4 | 3 | 12 | Measure full handling time, eligibility and costs; stop or redesign if needed | Management | No measured savings; 39% reduction and 4 extra hours unverified |
| R9 | Technical / ethical | Image instructions redirect the model or text becomes an Excel formula | 3 | 4 | 12 | Treat image text as data; fixed destinations; write text as text; test attacks | Developer | Prompt boundary and text handling exist; adversarial tests pending |
| R10 | Technical | Similar layouts create misleading confidence | 4 | 4 | 16 | Separate evaluation set with varied layouts and blur; report critical-field errors | Evaluation owner | Ten similar development documents only |
| R11 | Operational | Low adoption or duplicate manual work removes benefit | 3 | 3 | 9 | Involve assistant; train on exceptions; measure adoption and duplicate work | Operations lead | Adoption not measured |
| R12 | Operational | Temporary monthly batch is lost or contains an unwanted saved version | 3 | 3 | 9 | State session-only scope; inspect batch before download; remove last invoice or clear and rebuild | Assistant / developer | Two-invoice flow user-confirmed; no persistence or recovery |
| R13 | Operational | Duplicate invoice, voucher or mixed period enters a monthly draft | 3 | 4 | 12 | Reject duplicate images, supplier/invoice pairs and vouchers within batch; require one accounting year/month | Developer / supervisor | Simulated rejection checks passed; no CONCAR or previous-session lookup |

Prioritise R1, R5 and R10 for evaluation and human controls.
Resolve R3 and R4 before real client data.

Planned controls are not complete merely because they appear here.

## Pilot measurement and decision gate

1. Confirm privacy and access prerequisites before real data.
   First close synthetic test gaps, including switching documents
   and USD export.

2. Compare matched manual and assisted tasks. Record scanning/upload,
   entry/review, corrections, accounting inputs and export.
   Include failures and retries.
   Include supervisor effort, duplicate work and operational support.
   Keep API latency separate from active staff time.
   Count unavoidable waiting if it prevents other work.
   Compare equivalent tasks and output quality; record shared tasks too.
   Reconcile staff effort with maintenance costs to avoid double counting.

3. Measure extraction accuracy before correction, critical errors,
   corrected output quality, adoption and actual service costs.
   Synthetic review alerts do not always mean incorrect extraction.

4. Recalculate ROI with measured hours, eligible volume, actual staff
   cost and all material deployment costs.

5. Proposed targets:
   - At least 95% exact field match on separate evaluation data.
   - At least 20% lower comparable full active handling time.
   - Zero unapproved imports.
   - Correct agreed mappings.
   - Controlled CONCAR acceptance before deployment.

6. Management decides continue, improve or stop.
   Positive illustrative ROI does not override unresolved privacy,
   approval or critical-field issues.

## Sources and traceability

Internal sources:

- README.md
- cost_estimation/assumptions.md
- cost_estimation/cost_timeline.md
- feedback/round1_decision.md
- Saved development results and MVP evidence.

Original cost files remain Round 1 planning records.
This assessment extends them without rewriting historical evidence.

Pricing references checked on 1 December 2026:

- OpenAI:
  https://developers.openai.com/api/docs/models/gpt-4o-mini
- n8n:
  https://n8n.io/pricing/
- LangSmith:
  https://www.langchain.com/pricing

Confirm currency, billing commitments, included usage and retention.
USD 30 for n8n remains a planning allowance.

These sources are not full production quotes.
The staff rate, time reductions and extra effort are project
assumptions, not facts from the pricing websites.
