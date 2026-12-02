import json
import os
from io import BytesIO
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

import streamlit as st
import hashlib
from dotenv import load_dotenv
from PIL import Image, UnidentifiedImageError

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

st.set_page_config(
    page_title="AAA Invoice Assistant",
    page_icon="📄",
    layout="wide",
)

# Presentation styles only; business rules remain below.
st.markdown("""
<style>
.block-container {max-width: 1380px; padding-top: 4.5rem; padding-bottom: 3rem;}
h1 {font-size: 2.15rem !important; letter-spacing: -.04em;}
h2, h3 {letter-spacing: -.02em;}
div[data-testid="stForm"] {border-radius: 14px; padding: 1.2rem;}
.stButton > button, .stDownloadButton > button {border-radius: 9px; min-height: 2.7rem;}
.aaa-brand {color: #3b82f6; font-weight: 750; letter-spacing: .12em; font-size: .8rem;}
.aaa-steps {display: flex; flex-wrap: wrap; gap: .7rem; margin: 1.2rem 0 1.5rem;}
.aaa-step {flex: 1; min-width: 170px; padding: .8rem 1rem;
 border: 1px solid #64748b66; border-radius: 12px; font-weight: 600;}
.aaa-step span {color: #3b82f6; margin-right: .5rem;}
</style>
""", unsafe_allow_html=True)
st.title("AAA | Purchase Invoice Assistant")
st.write("From invoice image to reviewed Excel draft. You stay in control.")
st.info("Synthetic invoices only · Human review required · No accounting approval or import")
st.markdown("""
<div class="aaa-steps">
<div class="aaa-step"><span>01</span> Upload invoice</div>
<div class="aaa-step"><span>02</span> Review & correct</div>
<div class="aaa-step"><span>03</span> Export draft</div>
</div>
""", unsafe_allow_html=True)

webhook_url = os.getenv("N8N_WEBHOOK_URL", "").strip()
webhook_token = os.getenv("N8N_WEBHOOK_TOKEN", "").strip()

if not webhook_url or not webhook_token:
    st.error("Missing webhook configuration. Check your local .env file.")
    st.stop()

try:
    timeout = int(os.getenv("N8N_TIMEOUT_SECONDS", "60"))
    if timeout <= 0:
        raise ValueError
except ValueError:
    st.error("N8N_TIMEOUT_SECONDS must be a positive integer.")
    st.stop()

invoice_column, review_column = st.columns([1, 1.65], gap="large")
with invoice_column:
    st.subheader("01 · Invoice")
    st.caption("Choose one synthetic PNG or JPEG, up to 10 MB.")
    uploaded = st.file_uploader(
        "Choose a synthetic invoice",
        type=["png", "jpg", "jpeg"],
    )

    if uploaded is not None:
        image_bytes = uploaded.getvalue()

        image_id = hashlib.sha256(image_bytes).hexdigest()

        if st.session_state.get("image_id") != image_id:
            st.session_state["image_id"] = image_id
            st.session_state["extraction_result"] = None

        if not image_bytes or len(image_bytes) > 10 * 1024 * 1024:
            st.error("Choose a non-empty image smaller than 10 MB.")
            st.stop()

        try:
            with Image.open(BytesIO(image_bytes)) as image:
                image.verify()
                image_format = image.format

            if image_format not in {"PNG", "JPEG"}:
                raise ValueError("Unsupported image format")
        except (UnidentifiedImageError, OSError, ValueError):
            st.error("The file is not a readable PNG or JPEG image.")
            st.stop()

        st.image(image_bytes, caption=uploaded.name, width="stretch")

        if st.button("Extract invoice data", type="primary"):
            separator = "&" if "?" in webhook_url else "?"
            request_url = (
                webhook_url
                + separator
                + urlencode({"file_name": uploaded.name})
            )

            request = Request(
                request_url,
                data=image_bytes,
                headers={
                    "Content-Type": (
                        "image/png" if image_format == "PNG" else "image/jpeg"
                    ),
                    "x-aaa-token": webhook_token,
                },
                method="POST",
            )

            result = None

            with st.spinner("Extracting and validating invoice data..."):
                try:
                    with urlopen(request, timeout=timeout) as response:
                        result = json.loads(response.read().decode("utf-8"))

                    if not isinstance(result, dict):
                        raise ValueError("Expected a JSON object")

                except HTTPError as error:
                    if error.code in {401, 403}:
                        st.error("Authentication failed. Check the webhook token.")
                    elif error.code == 404:
                        st.error(
                            "Webhook unavailable. For the test URL, click "
                            "'Execute workflow' in n8n before submitting."
                        )
                    else:
                        st.error(f"The workflow returned HTTP {error.code}.")
                except (URLError, TimeoutError):
                    st.error(
                        "The connection failed or timed out. Check n8n "
                        "before retrying; the request may already be processing."
                    )
                except (ValueError, UnicodeDecodeError):
                    result = None
                    st.error("The workflow did not return a valid JSON object.")

                st.session_state["extraction_result"] = result

with review_column:
    st.subheader("02 · Review & correct")
    if uploaded is None:
        st.info("Upload an invoice to start. Extracted fields will appear here.")
    elif not st.session_state.get("extraction_result"):
        st.info("Click Extract invoice data to prepare the review.")

    result = st.session_state.get("extraction_result") if uploaded is not None else None
    if isinstance(result, dict):
        if result.get("status") == "EXTRACTION_ERROR":
            st.error("Extraction failed. No invoice data is ready for review.")
        elif isinstance(result.get("extracted"), dict):
            alerts = result.get("alerts", [])
            if isinstance(alerts, list) and alerts:
                st.warning(f"{len(alerts)} validation alert(s). Check the original invoice.")
                with st.expander("View original validation alerts", expanded=True):
                    for alert in alerts:
                        st.write("• " + str(alert).replace("_", " "))
            else:
                st.info("Extraction complete. Compare every field with the invoice.")
            st.caption("Alerts describe the original extraction. Saved corrections are not automatically revalidated.")
        else:
            st.error("The response does not contain extracted invoice data.")

    saved_result = st.session_state.get("extraction_result")

    if (
        uploaded is not None
        and isinstance(saved_result, dict)
        and saved_result.get("status") != "EXTRACTION_ERROR"
        and isinstance(saved_result.get("extracted"), dict)
    ):
        st.write("Compare each value with the invoice and correct any errors.")

        review_id = (
            st.session_state["image_id"]
            + "_"
            + str(saved_result.get("response_id") or "no_response_id")
        )

        with st.form(key=f"review_{review_id}"):
            reviewed_fields = {}

            fields = saved_result["extracted"]
            groups = [
                ("Supplier", ["supplier_name", "supplier_id"]),
                ("Invoice details", ["invoice_number", "invoice_date", "due_date", "currency"]),
                ("Amounts & tax", ["taxable_base", "igv_rate", "igv_amount", "total_amount"]),
                ("Description", ["description"]),
            ]
            known = {field for _, names in groups for field in names}
            groups.append(("Other fields", [field for field in fields if field not in known]))
            for title, names in groups:
                names = [field for field in names if field in fields]
                if not names:
                    continue
                st.markdown(f"**{title}**")
                field_columns = st.columns(2)
                for index, field in enumerate(names):
                    value = fields[field]
                    target = st if field == "description" else field_columns[index % 2]
                    reviewed_fields[field] = target.text_input(
                        label=field.replace("_", " ").capitalize(),
                        value="" if value is None else str(value),
                        key=f"{review_id}_{field}",
                    )

            save_review = st.form_submit_button("Save review draft")

        if save_review:
            st.session_state["review_draft"] = {
                "image_id": st.session_state["image_id"],
                "response_id": saved_result.get("response_id"),
                "extracted": {
                    field: value.strip() or None
                    for field, value in reviewed_fields.items()
                },
                "approved": False,
            }
            st.success("Review draft saved. Next: complete the accounting details below.")

# Excel export of the saved review draft.
from openpyxl import Workbook

optional_review_bytes = None
export_draft = st.session_state.get("review_draft")
export_original = st.session_state.get("extraction_result")

if (
    uploaded is not None
    and isinstance(export_draft, dict)
    and isinstance(export_original, dict)
    and isinstance(export_original.get("extracted"), dict)
    and export_original.get("status") != "EXTRACTION_ERROR"
    and export_draft.get("image_id") == st.session_state.get("image_id")
    and export_draft.get("response_id") == export_original.get("response_id")
):
    workbook = Workbook()

    notes = workbook.active
    notes.title = "Read me"
    notes.append(["Status", "SYNTHETIC REVIEW DRAFT"])
    notes.append(["Accounting import approved", False])
    notes.append(["Scope", "Review only. Not a CONCAR import template."])
    notes.append(["Validation", "Edited values have not been revalidated."])
    notes.append(["Response ID", export_draft.get("response_id")])

    comparison = workbook.create_sheet("Review comparison")
    comparison.append([
        "Field",
        "Original AI value",
        "Saved review value",
        "Changed",
    ])

    original_fields = export_original["extracted"]
    reviewed_fields = export_draft["extracted"]

    for field in dict.fromkeys([*original_fields, *reviewed_fields]):
        original_value = original_fields.get(field)
        reviewed_value = reviewed_fields.get(field)

        comparison.append([
            field,
            original_value,
            reviewed_value,
            original_value != reviewed_value,
        ])

    alerts_sheet = workbook.create_sheet("Original alerts")
    alerts_sheet.append(["Original extraction alert"])

    for alert in export_original.get("alerts", []):
        alerts_sheet.append([str(alert)])

    for sheet in workbook:
        sheet.freeze_panes = "A2"

        for row in sheet:
            for cell in row:
                if isinstance(cell.value, str):
                    cell.data_type = "s"
                    cell.number_format = "@"

        for column in sheet.columns:
            sheet.column_dimensions[column[0].column_letter].width = 35

    excel_buffer = BytesIO()
    workbook.save(excel_buffer)

    optional_review_bytes = excel_buffer.getvalue()

if (
    uploaded is not None
    and isinstance(export_draft, dict)
    and isinstance(export_original, dict)
    and export_draft.get("image_id") == st.session_state.get("image_id")
    and export_draft.get("response_id") == export_original.get("response_id")
):
    st.divider()
    st.subheader("03 · Prepare Excel draft")
    st.markdown("**Accounting details**")
    st.caption(
        "Enter the accounting details confirmed by your team. "
        "The AI does not assign accounts or cost centres."
    )

    accounting_key = (
        str(export_draft["image_id"])
        + "_"
        + str(export_draft.get("response_id"))
    )

    with st.form(key=f"accounting_{accounting_key}"):
        accounting_date = st.date_input(
            "Accounting date",
            value=None,
        )
        voucher = st.text_input(
            "Comprobante — 6 digits (MM + sequence)",
            max_chars=6,
        )
        payable_account = st.text_input(
            "Accounts payable account",
            max_chars=8,
        )
        expense_account = st.text_input(
            "Expense or cost account",
            max_chars=8,
        )
        cost_centre = st.text_input(
            "Cost centre (optional)",
            max_chars=6,
        )

        st.write("Conversion type: M — Compra")

        save_accounting = st.form_submit_button(
            "Save accounting draft"
        )
    accounting_errors = []

    if save_accounting:
        st.session_state.pop("accounting_draft", None)

        if accounting_date is None:
            accounting_errors.append("Enter the accounting date.")

        voucher_value = voucher.strip()

        if len(voucher_value) != 6 or not voucher_value.isascii() or not voucher_value.isdigit():
            accounting_errors.append(
                "Comprobante must contain exactly 6 digits."
            )
        elif accounting_date is not None:
            if voucher_value[:2] != accounting_date.strftime("%m"):
                accounting_errors.append(
                    "The first two digits must match the accounting month."
                )
            if voucher_value[2:] == "0000":
                accounting_errors.append(
                    "The sequence must be greater than 0000."
                )

        for label, value in [
            ("Accounts payable account", payable_account),
            ("Expense or cost account", expense_account),
        ]:
            if not value.strip():
                accounting_errors.append(f"Enter {label.lower()}.")
            elif not value.strip().isascii() or not value.strip().isdigit():
                accounting_errors.append(f"{label} must contain digits only.")

        for message in accounting_errors:
            st.error(message)


    if save_accounting and not accounting_errors:
        st.session_state["accounting_draft"] = {
            "image_id": export_draft["image_id"],
            "response_id": export_draft.get("response_id"),
            "accounting_date": (
                accounting_date.isoformat()
                if accounting_date is not None else None
            ),
            "voucher": voucher.strip(),
            "payable_account": payable_account.strip(),
            "expense_account": expense_account.strip(),
            "cost_centre": cost_centre.strip(),
            "conversion_type": "M",
            "approved": False,
        }
        st.success(
            "Accounting draft saved. Import is not approved."
        )

concar_review = st.session_state.get("review_draft")
concar_accounting = st.session_state.get("accounting_draft")
concar_original = st.session_state.get("extraction_result")

from copy import deepcopy
from concar_export import build_concar_monthly_draft

batch = st.session_state.setdefault("monthly_draft", [])
current_ready = (
    uploaded is not None
    and isinstance(concar_review, dict)
    and isinstance(concar_accounting, dict)
    and isinstance(concar_original, dict)
    and concar_original.get("status") != "EXTRACTION_ERROR"
    and concar_review.get("image_id") == st.session_state.get("image_id")
    and concar_review.get("response_id") == concar_original.get("response_id")
    and concar_accounting.get("image_id") == concar_review.get("image_id")
    and concar_accounting.get("response_id") == concar_review.get("response_id")
)
template_path = ROOT / "mvp" / "templates" / "concar_purchase_template_blank.xlsx"
if current_ready:
    st.markdown("**Add the saved invoice to your monthly draft**")
    st.caption("Save both forms after changes. Once added, the batch keeps a copy of those saved values.")
    if st.button("Add invoice to monthly draft", type="primary"):
        candidate = batch + [{"review": deepcopy(concar_review), "accounting": deepcopy(concar_accounting)}]
        try:
            build_concar_monthly_draft(template_path, candidate)
        except ValueError as error:
            st.error(str(error))
        except Exception:
            st.error("The template could not be processed. Check the blank Excel template.")
        else:
            st.session_state["monthly_draft"] = candidate
            batch = candidate
            st.success("Invoice added. Upload another invoice or download the monthly draft below.")

if batch:
    st.divider()
    st.subheader("Monthly CONCAR draft")
    period = batch[0]["accounting"]["accounting_date"][:7]
    st.caption(f"Period: {period} · {len(batch)} invoice(s) · Session only")
    st.info("This list is temporary. It is lost when the session ends or the server restarts.")
    st.table([
        {"Invoice": entry["review"]["extracted"]["invoice_number"],
         "Supplier": entry["review"]["extracted"]["supplier_name"],
         "Comprobante": entry["accounting"]["voucher"],
         "Currency": entry["review"]["extracted"]["currency"],
         "Total": entry["review"]["extracted"]["total_amount"]}
        for entry in batch
    ])
    st.warning("Synthetic draft only. Do not import into CONCAR. No accounting approval is granted.")
    try:
        monthly_bytes = build_concar_monthly_draft(template_path, batch)
    except ValueError as error:
        st.error(str(error))
    except Exception:
        st.error("The monthly draft could not be generated. Check the blank template.")
    else:
        st.download_button(
            label="Download monthly CONCAR draft", data=monthly_bytes,
            file_name=f"AAA_CONCAR_{period}_SYNTHETIC_DRAFT_DO_NOT_IMPORT.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            type="primary",
        )
    if st.button("Remove last invoice"):
        st.session_state["monthly_draft"] = batch[:-1]
        st.rerun()
    if st.button("Clear monthly draft"):
        st.session_state["monthly_draft"] = []
        st.rerun()

if optional_review_bytes is not None:
    with st.expander("Optional · Download review Excel", expanded=False):
        st.caption(
            "Optional comparison of original AI values and saved corrections. "
            "You do not need this download to prepare the CONCAR draft. "
            "After editing fields, save the review again before downloading."
        )
        st.download_button(
            label="Download review Excel",
            data=optional_review_bytes,
            file_name="AAA_synthetic_review_draft.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )
