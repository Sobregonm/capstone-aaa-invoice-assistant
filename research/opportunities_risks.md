# Opportunities and Risks

## Scope

AI-assisted purchase invoice extraction for one client of AAA.
The assistant reviews draft data before export and CONCAR upload.

The opportunities below are hypotheses, not measured benefits.
Risk ratings are preliminary project assessments.

## Opportunities

| Opportunity | How we will check it |
|---|---|
| Reduce manual data entry | Compare manual entry with capture, extraction and review time |
| Detect missing or inconsistent fields earlier | Test documents with known issues |
| Apply internal rules consistently | Check subledger, sequence and currency mapping |
| Make extraction observable | Record inputs, outputs, latency and estimated API cost |
| Give staff more time for review | Measure the complete workflow during a pilot |

## Preliminary risk register

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Wrong extraction of amounts, dates or invoice numbers | Medium | High | Compare with reference values and require human review |
| Poor image quality hides information | High | High | Flag unreadable fields and request a new capture |
| Duplicate invoice or reused voucher number | Medium | High | Check document identifiers and confirm the last system number |
| Sensitive information reaches external services or logs | Medium | High | Use synthetic data in the capstone; assess access, retention and providers before a pilot |
| Incorrect rounding or tax assumptions | Medium | High | Use explicit arithmetic rules; flag differences; do not silently change amounts |
| Staff accept incorrect output without checking | Medium | High | Require review and train users on system limits |
| API failure interrupts processing | Medium | Medium | Show clear errors and preserve the manual workflow |
| Mobile capture and review remove expected time savings | Medium | High | Include these activities in time measurements |
| Exported Excel does not match CONCAR requirements | Medium | High | Preserve the agreed template and validate import compatibility in a test environment |

## Human responsibilities

- Select the client and accounting period.
- Confirm the last voucher number used in CONCAR.
- Review extracted fields and resolve warnings.
- Complete the expense account and cost centre.
- Approve the final file and upload it manually.

## Limits and open points

- No savings or error reduction have been demonstrated.
- No production import compatibility has been established.
- A 0.01 difference is flagged, not automatically accepted.
- Legal applicability and obligations require a separate assessment.
- Initial documents with detracción or credit notes are routed
  to manual handling.