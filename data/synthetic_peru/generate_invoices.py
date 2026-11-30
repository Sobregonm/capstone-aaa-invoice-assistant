import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
IMAGES = ROOT / "images"
IMAGES.mkdir(exist_ok=True)

font_path = "/System/Library/Fonts/Supplemental/Arial.ttf"
try:
    font = ImageFont.truetype(font_path, 28)
    title_font = ImageFont.truetype(font_path, 36)
except OSError:
    font = ImageFont.load_default()
    title_font = font

records = []

for number in range(1, 11):
    doc_id = f"PE-DEV-{number:03d}"
    base = Decimal(100 + number * 35)
    tax = (base * Decimal("0.18")).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    total = base + tax
    warnings = []

    issue_date = f"2026-10-{number:02d}"
    if number == 9:
        issue_date = None
        warnings.append("missing_invoice_date")

    if number == 10:
        total += Decimal("0.01")
        warnings.append("total_mismatch")

    currency = "USD" if number % 3 == 0 else "PEN"

    expected = {
        "doc_id": doc_id,
        "supplier_name": f"Proveedor Ficticio {number:02d}",
        "supplier_id": "00000000000",
        "invoice_number": f"FTEST-{number:06d}",
        "invoice_date": issue_date,
        "due_date": None,
        "currency": currency,
        "taxable_base": str(base.quantize(Decimal("0.01"))),
        "igv_rate": "18",
        "igv_amount": str(tax),
        "total_amount": str(total.quantize(Decimal("0.01"))),
        "description": "Compra de materiales de oficina",
        "expected_warnings": warnings,
        "synthetic": True,
        "split": "development",
    }

    image = Image.new("RGB", (1500, 1800), "white")
    draw = ImageDraw.Draw(image)

    draw.text(
        (70, 60), "DOCUMENTO SINTETICO - SIN VALIDEZ",
        fill="red", font=title_font
    )

    lines = [
        f"Identificador de prueba: {doc_id}",
        "FACTURA DE PRUEBA",
        f"Proveedor: {expected['supplier_name']}",
        "RUC: 00000000000 (FICTICIO, NO VALIDO)",
        f"Numero: {expected['invoice_number']}",
        "Cliente: Cliente Ficticio AAA",
        f"Fecha de emision: {issue_date or 'NO INDICADA'}",
        f"Moneda: {currency}",
        "",
        expected["description"],
        f"Base imponible: {expected['taxable_base']}",
        "Tasa IGV del ejemplo: 18%",
        f"IGV: {expected['igv_amount']}",
        f"Importe total: {expected['total_amount']}",
        "",
        "Solo para desarrollo del capstone.",
        "No registrar en sistemas contables reales.",
    ]

    for index, line in enumerate(lines):
        draw.text((70, 170 + index * 70), line, fill="black", font=font)

    image.save(IMAGES / f"{doc_id}.png")
    records.append(expected)

(ROOT / "expected_development.json").write_text(
    json.dumps(records, indent=2, ensure_ascii=False),
    encoding="utf-8",
)

print(f"Created {len(records)} synthetic invoice images.")
print("Created expected_development.json.")
print("Development data only; not an unseen test set.")