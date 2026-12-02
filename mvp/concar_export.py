import re
from datetime import datetime
from decimal import Decimal
from io import BytesIO
from pathlib import Path

from openpyxl import load_workbook


def build_concar_draft(template_path, review, accounting):
    """Create a synthetic draft using the supplied purchase template."""
    template_path = Path(template_path)

    if not template_path.is_file():
        raise ValueError("The blank CONCAR template was not found.")

    if (
        review.get("image_id") != accounting.get("image_id")
        or review.get("response_id") != accounting.get("response_id")
    ):
        raise ValueError("The review and accounting details do not match.")

    fields = review.get("extracted")
    if not isinstance(fields, dict):
        raise ValueError("Save the invoice review first.")

    def required_text(field, max_length):
        value = fields.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Missing value: {field}.")

        value = value.strip()
        if len(value) > max_length:
            raise ValueError(
                f"{field} exceeds {max_length} characters."
            )
        return value

    def parse_date(value, label, optional=False):
        if value in (None, "") and optional:
            return None
        if not isinstance(value, str):
            raise ValueError(f"Missing or invalid date: {label}.")
        try:
            parsed = datetime.strptime(value, "%Y-%m-%d")
        except ValueError:
            raise ValueError(f"{label} must use YYYY-MM-DD.") from None
        if parsed.strftime("%Y-%m-%d") != value:
            raise ValueError(f"{label} must use YYYY-MM-DD.")
        return parsed

    def amount(field):
        value = fields.get(field)
        if not isinstance(value, str) or not re.fullmatch(
            r"[0-9]+\.[0-9]{2}", value
        ):
            raise ValueError(
                f"{field} must be a decimal string, such as 135.00."
            )
        number = Decimal(value)
        if number > Decimal("999999999999.99"):
            raise ValueError(f"{field} is too large for this MVP.")
        return float(number)

    supplier_name = required_text("supplier_name", 40)
    supplier_id = required_text("supplier_id", 11)

    if not re.fullmatch(r"[0-9]{11}", supplier_id):
        raise ValueError("Supplier ID must contain 11 digits.")

    invoice_number = required_text("invoice_number", 20)
    currency = required_text("currency", 3)

    if currency not in {"PEN", "USD"}:
        raise ValueError("Only PEN and USD are supported.")

    accounting_date = parse_date(
        accounting.get("accounting_date"), "Accounting date"
    )
    invoice_date = parse_date(
        fields.get("invoice_date"), "Invoice date"
    )
    due_date = parse_date(
        fields.get("due_date"), "Due date", optional=True
    )

    voucher = accounting.get("voucher", "")
    if not re.fullmatch(r"[0-9]{6}", voucher):
        raise ValueError("Comprobante must contain 6 digits.")
    if (
        voucher[:2] != accounting_date.strftime("%m")
        or voucher[2:] == "0000"
    ):
        raise ValueError("Invalid accounting month or sequence.")

    for key in ("payable_account", "expense_account"):
        if not re.fullmatch(r"[0-9]{1,8}", accounting.get(key, "")):
            raise ValueError(f"Invalid account: {key}.")

    cost_centre = accounting.get("cost_centre", "")
    if len(cost_centre) > 6:
        raise ValueError("Cost centre exceeds 6 characters.")

    rate = required_text("igv_rate", 4)
    if rate not in {"0", "10", "10.5", "18"}:
        raise ValueError("IGV rate is not supported by the template.")

    workbook = load_workbook(template_path)

    if workbook.sheetnames != ["CargaComprasMasivo"]:
        raise ValueError("Use the verified blank purchase template.")

    sheet = workbook["CargaComprasMasivo"]
    if any(
        cell.value is not None
        for row in sheet.iter_rows(min_row=4)
        for cell in row
    ):
        raise ValueError("The template still contains purchase data.")

    values = {
        "B": "11",
        "C": voucher,
        "D": accounting_date,
        "E": invoice_date,
        "F": due_date,
        "G": "FT",
        "H": invoice_number,
        "I": "6",
        "J": supplier_id,
        "K": supplier_name,
        "L": {"PEN": "MN", "USD": "US"}[currency],
        "M": amount("taxable_base"),
        "N": amount("igv_amount"),
        "S": amount("total_amount"),
        "X": "M",
        "AD": accounting["payable_account"],
        "AE": accounting["expense_account"],
        "AF": cost_centre or None,
        "AJ": float(Decimal(rate)),
    }

    for column, value in values.items():
        cell = sheet[f"{column}4"]
        cell.value = value

        if isinstance(value, str):
            cell.data_type = "s"
            cell.number_format = "@"
        elif isinstance(value, datetime):
            cell.number_format = "dd/mm/yyyy"
        elif column in {"M", "N", "S"}:
            cell.number_format = "0.00"

    notes = workbook.create_sheet("Draft status")
    notes.append(["Status", "SYNTHETIC DRAFT - DO NOT IMPORT"])
    notes.append(["Approved", False])
    notes.append(["Response ID", review.get("response_id")])
    notes.append([
        "Scope",
        "Standard invoices only. FT document type and RUC identity type.",
    ])
    notes.append([
        "Limits",
        "No SUNAT, account catalogue or duplicate voucher verification.",
    ])
    notes.append([
        "Review",
        "Amounts are copied as saved. Tax and total checks remain required.",
    ])
    notes.column_dimensions["A"].width = 20
    notes.column_dimensions["B"].width = 85

    for row in notes:
        for cell in row:
            if isinstance(cell.value, str):
                cell.data_type = "s"

    output = BytesIO()
    workbook.save(output)
    return output.getvalue()

def build_concar_monthly_draft(template_path, entries):
    """Combine validated synthetic drafts for one accounting period in memory."""
    from copy import copy

    if not entries:
        raise ValueError("Add at least one invoice to the monthly draft.")
    period = None
    seen_images, seen_invoices, seen_vouchers = set(), set(), set()
    output_book = None
    trace_rows = []
    for index, entry in enumerate(entries):
        review, accounting = entry["review"], entry["accounting"]
        # Reuse all existing format, matching and template checks.
        validated = load_workbook(BytesIO(build_concar_draft(template_path, review, accounting)))
        current_period = accounting["accounting_date"][:7]
        if period is not None and current_period != period:
            raise ValueError("All invoices must use the same accounting year and month.")
        period = current_period
        fields = review["extracted"]
        invoice_key = (fields["supplier_id"].strip(), fields["invoice_number"].strip().upper())
        image_id = review.get("image_id")
        voucher = accounting["voucher"]
        if image_id in seen_images or invoice_key in seen_invoices:
            raise ValueError("This invoice is already in the monthly draft.")
        if voucher in seen_vouchers:
            raise ValueError("Use a different comprobante for each invoice in this draft.")
        seen_images.add(image_id)
        seen_invoices.add(invoice_key)
        seen_vouchers.add(voucher)
        if output_book is None:
            output_book = validated
        else:
            source = validated["CargaComprasMasivo"]
            target = output_book["CargaComprasMasivo"]
            for row in source.iter_rows(min_row=4, max_row=4):
                for cell in row:
                    dest = target.cell(row=4 + index, column=cell.column, value=cell.value)
                    dest._style = copy(cell._style)
                    dest.data_type = cell.data_type
                    dest.alignment = copy(cell.alignment)
            target.row_dimensions[4 + index].height = source.row_dimensions[4].height
        trace_rows.append([4 + index, fields["invoice_number"], review.get("response_id"), False])
    notes = output_book["Draft status"]
    notes.append(["Accounting period", period])
    notes.append(["Invoice count", len(entries)])
    notes.append(["Batch checks", "Duplicates checked within this session draft only; no CONCAR lookup."])
    notes.append(["Excel row", "Invoice number", "Response ID", "Approved"])
    for row in trace_rows:
        notes.append(row)
    for row in notes:
        for cell in row:
            if isinstance(cell.value, str):
                cell.data_type = "s"
    buffer = BytesIO()
    output_book.save(buffer)
    return buffer.getvalue()
