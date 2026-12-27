import re
import pytesseract
from models import Invoice
from PIL import Image, ImageOps
from database import save_invoice

import os
pytesseract.pytesseract.tesseract_cmd = os.environ.get(
    "TESSERACT_CMD",
    r"E:\Invoice tutorial\tesseract\tesseract.exe",
)

PATTERNS = {
    "invoice_number": r"invoice\s*(?:no\.?|number|#)\s*:?\s*([A-Z0-9-]+)",
    "date": r"date\s*:?\s*(\d{1,4}[/.-]\d{1,2}[/.-]\d{1,4})",
    "tax": r"^\s*(?:tax|vat)\b.*?([\d,]+\.\d{2})\s*$",
    "total": r"^\s*(?:grand\s+)?total(?:\s+due)?\s*:?\s*[£$€]?\s*([\d,]+\.\d{2})",
    "discount": r"^\s*discount\b.*?([\d,]+\.\d{2})",
    "vendor_name": r"^(.+?)\s+Invoice Number",
    "currency": r"Currency:\s*([A-Z]{3})",
}


def read_text(path: str) -> str:
    image = ImageOps.grayscale(Image.open(path))
    return pytesseract.image_to_string(image, lang="eng")


def parse_fields(text: str) -> dict:
    result = {}
    for name, pattern in PATTERNS.items():
        match = re.search(pattern, text, re.IGNORECASE | re.MULTILINE)
        result[name] = match.group(1) if match else None
    return result


ITEM_PATTERN = (
    r"^(.+?)\s+(\d+(?:[.,]\d+)?)\s+[£$€]?([\d,]+\.\d{2})"
    r"\s+[£$€]?([\d,]+\.\d{2})\s*$"
)


def parse_items(text: str) -> list[dict]:
    items = []
    for desc, qty, price, _ in re.findall(ITEM_PATTERN, text, re.MULTILINE):
        items.append({
            "description": desc,
            "quantity": qty,
            "unit_price": price.replace(",", ""),
        })
    return items


if __name__ == "__main__":
    text = read_text("invoice.jpeg")
    fields = parse_fields(text)
    fields["discount"] = fields["discount"] or "0.00"
    for key in ("tax", "discount", "total"):
        if fields[key]:
            fields[key] = fields[key].replace(",", "")
    invoice = Invoice(**fields, items=parse_items(text))
    print("Needs review", not invoice.check_total())
    print("Saved :", save_invoice(invoice))
