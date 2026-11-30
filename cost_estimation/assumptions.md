# Cost Assumptions

Planning date: 30 November 2026.
Budget currency: USD.

These are planning estimates, not supplier quotes or actual bills.

| Item | Assumption | Basis |
| --- | --- | --- |
| Consulting rate | USD 25/hour | Academic assumption agreed for this project |
| Monthly volume | 900 invoices | Reported estimate for one client |
| Working days | 22/month | Planning assumption |
| Current template entry time | 88 hours/month | Reported 4 hours/day × 22 days |
| AI calls | One extraction call per invoice | Current workflow design |
| Example input tokens | 25,782 per call | Observed development runs |
| Example output tokens | 119 per call | Representative development run; actual usage varies |
| API retry allowance | 20% extra calls | Budget assumption, not an observed retry rate |
| n8n budget | USD 30/month | Planning allowance; confirm plan, currency and billing terms |
| LangSmith budget | USD 0/month | One Developer seat, base traces within included allowance |
| Maintenance | 2 hours/month at USD 25/hour | Planning assumption |
| Existing equipment | Existing phone and computer | No new equipment budgeted |

## Pricing references

Checked on 30 November 2026.

- OpenAI GPT-4o mini:
  USD 0.15 per million input tokens and
  USD 0.60 per million output tokens.
  https://developers.openai.com/api/docs/models/gpt-4o-mini

- n8n Starter:
  EUR 20/month, billed annually, with 2,500 executions/month.
  The USD 30 allowance is a budget assumption, not an exchange-rate conversion.
  https://n8n.io/pricing/

- LangSmith Developer:
  USD 0 per seat/month, one seat and up to 5,000 base traces/month.
  Other usage or retention options may create charges.
  https://www.langchain.com/pricing

## Limits

The bootcamp n8n environment is not a confirmed production service.

Scanning and human review remain necessary.
Their time and labour cost must be measured during the pilot.

No time savings, salary savings or error reduction are proven.

Taxes, exchange-rate changes, additional storage, legal advice,
new equipment and production security services are not included.
These items must be checked before approving a pilot budget.

The 88 hours cover template entry only, not reconciliation
or error correction.