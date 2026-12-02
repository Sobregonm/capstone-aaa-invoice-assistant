# Strategic Deployment and Commercialisation Plan

Author: Sandra Obregon.
Updated: 1 December 2026.

## 1. Strategic objective

Help AAA prepare purchase-invoice data for one client with less manual
copying, while keeping accounting decisions and review with staff.

The immediate objective is a controlled pilot decision.
It is not full deployment or automatic accounting import.

The current MVP demonstrates the workflow with synthetic invoices.
Time savings, production reliability and financial returns remain
unproven.

## 2. Deployment model

The initial model is an internal tool supported by an implementation
and maintenance service.

AAA management is the budget owner.
The accounting assistant is the main user.
The accounting supervisor owns operational acceptance.

The application does not replace the accountant or CONCAR.
It prepares a reviewed draft that still needs accounting controls.

## 3. Phases and timeline

This plan uses a two-month preparation and pilot period, consistent
with the ROI assumption of no credited benefit in months 1 and 2.

It is a proposed deployment schedule, separate from the bootcamp
submission deadline.

| Phase | Timing | Scope | Main output |
| --- | --- | --- | --- |
| POC | Completed in Round 1 | Synthetic extraction, basic checks and monitoring | Original n8n workflow and evidence |
| MVP readiness | Weeks 1–2 | Close critical synthetic test gaps and document operation | Tested demonstration and instructions |
| Pilot preparation | Weeks 3–4 | Measure baseline, confirm providers, access and legal arrangements | Approved pilot protocol or decision to remain synthetic |
| Controlled pilot | Weeks 5–8 | One client, one assistant, supervisor review, up to 100 authorised standard invoices | Measured results and updated business case |
| Decision gate | End of month 2 | Review quality, time, cost, controls and staff feedback | Continue, improve or stop |
| Full deployment | Month 3 onward, only if approved | Gradually increase eligible volume for the same client | Controlled operational service |
| Possible scale | After stable operation | Assess another client or document type separately | New scope and approval |

The dates depend on staff availability and approvals.
If real-data prerequisites are incomplete, continue synthetic testing.
Do not bypass the approval gate to meet the calendar.

Benefits from month 3 in the ROI are a scenario assumption,
not a promise that deployment will start then.

## 4. MVP readiness priorities

Focus on issues that can invalidate the demonstration or pilot:

- Retain the confirmed document-switching behaviour: individual data
  clears while invoices already added to the monthly batch remain.
- Check USD mapping and additional date and identifier cases.
- Test missing fields and invalid responses.
- Keep the current synthetic CONCAR file clearly non-importable.
- Remove simulated or pinned data from the workflow.
- Verify the saved workflow export and installation instructions.
- Record a 2–5 minute MVP demonstration with two invoices added to one
  monthly workbook. Local user testing of this flow was confirmed.

The MVP already combines individually reviewed invoices in a temporary
monthly draft. The user confirmed a two-invoice demonstration.
It is held only in session memory; it has no persistence or recovery.

Do not add SIRE integration, automatic bulk extraction or automatic import
to the bootcamp scope.

## 5. Pilot scope and operating controls

The proposed pilot covers up to 100 authorised standard invoices
for one client.

Before real data:

- Confirm legal roles, legal basis and applicable local rules.
- Approve providers, contracts, transfers and retention.
- Configure controlled access and an authenticated published webhook.
- Define staff responsibilities and escalation.
- Establish a durable review and approval record.
- Agree a controlled export-acceptance procedure.

The current synthetic draft includes an additional Draft status sheet.
It must not be imported into CONCAR.

A future import candidate requires a separately approved output
format and acceptance test. Removing a warning is not sufficient.

Use manual processing as the fallback.
The supervisor can pause the pilot after a serious data exposure,
wrong-document association or critical accounting-control failure.

## 6. KPIs and phase gates

Targets below are proposed, not achieved.

| Phase | KPI | Proposed acceptance criterion |
| --- | --- | --- |
| POC | Traceability | Retain original workflow, outputs and monitoring evidence |
| MVP | Functional completion | Upload, extraction, correction and draft download work end to end |
| MVP | Failure handling | Extraction failures do not create usable accounting outputs |
| Pilot | Extraction quality | At least 95% exact field match before correction on separate evaluation data |
| Pilot | Critical fields | Report supplier ID, invoice number, dates and tax errors separately; supervisor accepts corrected output |
| Pilot | Active handling time | At least 20% reduction for comparable full tasks |
| Pilot | Accounting control | Zero unapproved imports |
| Pilot | Export quality | All agreed mappings pass controlled tests |
| Pilot | Privacy and access | No unresolved serious incident; required arrangements approved |
| Pilot | Adoption | Record use, exceptions and duplicate manual work; agree acceptance with users |
| Pilot | Business case | Positive useful capacity after full incremental costs, with a margin accepted by management |
| Full deployment | Stability | Monitor failures, review workload, costs and critical errors at agreed intervals |

Measure scanning/upload, review, correction, accounting inputs and
export separately. Include supervisor effort, exceptions, retries,
duplicate work and operational support. Count unavoidable waiting when
it prevents other work. Keep model latency separate from staff time.
Compare equivalent tasks and output quality. Deduct extra effort once;
technical maintenance is already priced in monthly operations.

The 20% full-process pilot target is separate from the 39% gross-entry
ROI assumption. Meeting the target alone does not validate the ROI.

A high average accuracy score does not override an unresolved
critical-field or privacy problem.

## 7. Business case and funding

The agreed planning model uses:

- Implementation budget: USD 1,440.
- Additional pilot support: USD 100.
- One-time amount for ROI: USD 1,540.
- Monthly operating subtotal: USD 84.25.
- Two-month launch amount: USD 1,708.50.

These are partial internal planning budgets, not supplier quotations
or a complete production price.

The base case assumes a 39% gross entry reduction because AI extracts
fields instead of staff typing every value. From 88 entry hours/month,
this releases 34.32 gross hours. Deducting 4 additional handling hours
leaves 30.32 net hours/month, valued at USD 303.20 at USD 10/hour.
After USD 84.25 monthly operations, the monthly contribution is USD 218.95.

With USD 1,540 upfront, costs from month 1 and no credited benefits in
months 1–2, estimated capacity-value ROI is 18.86% at 12 months and
125.43% at 36 months. Break-even is approximately 9.80 months from
initiation, during month 10. These are assumptions, not measured returns.

Conservative/base/optimistic scenarios assume 20%/39%/50% gross entry
reduction and the same 4 extra hours. Replace assumptions with full
pilot measurements before funding deployment.

See roi_risk_assessment.md for scenarios, exclusions and calculations.

## 8. Go-to-market and commercialisation

### Initial buyer and channel

Start with AAA management and the accounting supervisor.
Use a direct discovery meeting, a synthetic demonstration and a
scoped pilot proposal.

The initial buying decision is whether to fund a controlled internal
pilot, not whether to buy a general-purpose SaaS product.

### Initial funding level

Use USD 1,708.50 as the current partial two-month planning amount,
subject to full cost review and approval.

Do not present this amount as an all-inclusive commercial quotation.
Client review labour and other exclusions still need pricing.

### Value proposition

The tool connects extraction, visible exceptions, human correction
and the client's purchase-template structure.

The proposed differentiator is fit with the accounting workflow and
review controls. Superior accuracy or lower total cost than existing
products has not been demonstrated.

### Commercial model

Begin as an internal tool with implementation and maintenance support.
Do not launch a multi-client SaaS service during this project.

If the pilot proves value, a future service could use:

- A fixed implementation fee for agreed setup and training.
- A monthly support fee with defined service limits.
- Transparent provider-usage charges and change-request pricing.

External selling prices are not yet approved.
Set them only after measuring full delivery and support costs,
comparing alternatives and confirming willingness to pay.

If a commercial price differs from the current internal budget,
recalculate the customer's ROI before making a proposal.

## 9. Stakeholder communication

| Stakeholder | Communication | Timing | Owner |
| --- | --- | --- | --- |
| Management | Budget, risks and decision summary | Start, midpoint and decision gate | Project lead |
| Assistant | Walkthrough, exception guidance and feedback | Before pilot and weekly during pilot | Operations lead |
| Supervisor | Critical errors, corrected outputs and approval issues | Weekly and immediately for serious issues | Project lead |
| Technical owner | Failures, costs, changes and access | Weekly and on incidents | Developer |
| Client and privacy/legal contact | Data scope, providers, retention and rights | Before real data and when arrangements change | Management |

Record decisions and scope changes.
Do not imply client approval that has not been obtained.

## 10. Full deployment conditions

Full deployment requires:

- Accepted quality and critical-field controls.
- Measured handling-time benefit.
- An updated positive business case with material costs included.
- Approved data handling and service arrangements.
- Durable human approval before accounting import.
- Controlled CONCAR format acceptance.
- Staff training, support ownership and a manual fallback.

Increase volume gradually and review performance.
Do not assume all 900 monthly documents are eligible.

## 11. Future extensions

Possible later work:

- Independent SIRE matching.
- More layouts and document types.
- Stronger supplier ID and IGV checks.
- Persistent review history and user roles.
- Automatic bulk extraction and persistent batch management.
  Combining individually reviewed invoices in a temporary monthly draft
  is already part of the demonstration.
- Additional clients.

Each extension requires its own scope, tests, data assessment
and business case.

## 12. Sources

- use_case_definition.md
- roi_risk_assessment.md
- compliance/eu_ai_act_compliance.md
- compliance/gdpr_documentation.md
- feedback/round1_decision.md
- cost_estimation/assumptions.md
- cost_estimation/cost_timeline.md
- Teacher's POC/MVP clarification of 1 December 2026.
