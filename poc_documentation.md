# Round 1 POC Documentation

The use case remains unchanged: purchase invoice data extraction
for one AAA client in Peru.

The original n8n POC is preserved in `n8n/workflow.json`.
Its detailed instructions remain in `n8n/poc_documentation.md`.

The POC receives a synthetic invoice image, calls OpenAI,
checks basic field and amount rules, and logs results in LangSmith.
It does not approve accounting entries or import into CONCAR.

The Round 2 MVP grows from this POC by adding a Streamlit interface,
manual corrections, accounting inputs and draft Excel downloads.

Following the teacher's clarification on 1 December 2026,
no separate POC improvement or POC recording is required for this
unchanged use case. The required recording demonstrates the MVP.

The adapted workflow used by the MVP is stored in
`poc/poc_workflow.json`. It does not replace the original Round 1 POC.