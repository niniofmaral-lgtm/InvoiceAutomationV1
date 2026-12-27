from models import Invoice, Item

data = {
    "vendor_name": "ABC Store",
    "invoice_number": "INV-001",
    "date": "2026-12-25",
    "currency": "GBP",
    "items": [
        {"description": "Notebook", "quantity": "2", "unit_price": "10.50"},
        {"description": "Pen", "quantity": "1", "unit_price": "5.00"},
    ],
    "tax": "2.60",
    "discount": "10.00",
    "total": "28.60",
}

invoice = Invoice(**data)
print(invoice.check_total())  # False: sample invoice total ignores the discount
print("Needs review:", not invoice.check_total())
