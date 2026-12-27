from decimal import Decimal
from models import Invoice
from ocr_extract import parse_fields, parse_items

SAMPLE_TEXT = """ABC STORE INVOICE
Invoice Number: INV-001
Invoice Date: 2026-12-25
Currency: GBP (£)
Notebook 2 £10.50 £21.00
Pen 1 £5.00 £5.00
Subtotal: £26.00
Discount: -£10.00
Tax: £2.60
Total: £28.60 GBP
"""

def test_sample_invoice_needs_review():
    # Sample total ignores the discount, so validation must flag it
    inv = Invoice(vendor_name="ABC Store", invoice_number="INV-001",
                  date="2026-12-25", currency="GBP",
                  items=[{"description": "Notebook", "quantity": "2", "unit_price": "10.50"},
                         {"description": "Pen", "quantity": "1", "unit_price": "5.00"}],
                  tax="2.60", discount="10.00", total="28.60")
    assert inv.check_total() is False

def test_correct_invoice_passes():
    inv = Invoice(vendor_name="ABC Store", invoice_number="INV-002",
                  date="2026-12-25", currency="GBP",
                  items=[{"description": "Notebook", "quantity": "2", "unit_price": "10.50"}],
                  tax="2.10", discount="0", total="23.10")
    assert inv.check_total() is True

def test_parse_items():
    items = parse_items(SAMPLE_TEXT)
    assert len(items) == 2
    assert items[0]["description"] == "Notebook"
    assert Decimal(items[0]["unit_price"]) == Decimal("10.50")

def test_parse_fields():
    fields = parse_fields(SAMPLE_TEXT)
    assert fields["invoice_number"] == "INV-001"
    assert fields["total"] == "28.60"
    assert fields["discount"] == "10.00"
