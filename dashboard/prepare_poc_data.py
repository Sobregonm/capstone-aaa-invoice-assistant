import csv
import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "langsmith/evidence"
OUTPUT = ROOT / "dashboard/data/poc_results.csv"

FIELDS = [
    "supplier_name", "supplier_id", "invoice_number",
    "invoice_date", "due_date", "currency", "taxable_base",
    "igv_rate", "igv_amount", "total_amount", "description",
]

references = json.loads(
    (ROOT / "data/synthetic_peru/expected_development.json").read_text()
)

rows = []
for expected in references:
    doc_id = expected["doc_id"]
    path = EVIDENCE / f"{doc_id}-monitored-validation.json"
    saved = json.loads(path.read_text())
    result = saved[0] if isinstance(saved, list) else saved

    extracted = result["extracted"]
    matches = sum(
        field in extracted and extracted[field] == expected[field]
        for field in FIELDS
    )

    monitoring = result["monitoring"]
    start = datetime.fromisoformat(
        monitoring["started_at"].replace("Z", "+00:00")
    )
    finish = datetime.fromisoformat(
        monitoring["finished_at"].replace("Z", "+00:00")
    )

    rows.append({
        "doc_id": doc_id,
        "matching_fields": matches,
        "checked_fields": len(FIELDS),
        "all_fields_match": int(matches == len(FIELDS)),
        "duration_seconds": round((finish - start).total_seconds(), 3),
        "review_required": int(result["status"] == "REVIEW_REQUIRED"),
        "approved": int(result["approved"]),
        "alerts": "; ".join(result["alerts"]),
        "evidence_type": "Synthetic development result",
    })

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
with OUTPUT.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)

print(f"Saved: {OUTPUT.relative_to(ROOT)}")
print(f"Documents: {len(rows)}")
print(f"All fields match: {sum(row['all_fields_match'] for row in rows)}")
print(
    "Mean duration:",
    round(sum(row["duration_seconds"] for row in rows) / len(rows), 3),
    "seconds",
)
print(f"Review required: {sum(row['review_required'] for row in rows)}")