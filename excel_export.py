import json
import sqlite3
from decimal import Decimal

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill


def export_to_excel(db_path="invoices.db", out_path="invoices.xlsx"):
    conn = sqlite3.connect(db_path)
    rows = conn.execute("SELECT data,needs_review FROM invoices").fetchall()
    conn.close()

    wb = Workbook()
    summary = wb.active
    summary.title = "Invoices"
    summary.append(["Vendor", "Number", "Date", "Currency",
                   "Tax", "Discount", "Total", "Needs Review"])

    items = wb.create_sheet(title="Items")
    items.append(["Number", "Description", "Quantity", "Unit Price"])

    red = PatternFill("solid", fgColor="FFC7CE")

    for data, needs_review in rows:
        inv = json.loads(data)
        summary.append([
            inv["vendor_name"], inv["invoice_number"], inv["date"],
            inv["currency"], Decimal(inv["tax"]), Decimal(inv["discount"]),
            Decimal(inv["total"]), "Yes" if needs_review else "No",
        ])
        if needs_review:
            for cell in summary[summary.max_row]:
                cell.fill = red
        for item in inv["items"]:
            items.append([
                inv["invoice_number"], item["description"],
                Decimal(item["quantity"]), Decimal(item["unit_price"]),
            ])
    for sheet in (summary, items):
        for cell in sheet[1]:
            cell.font = Font(bold=True)
        for column in "ABCDEFGH":
            sheet.column_dimensions[column].width = 18
        sheet.freeze_panes = "A2"
    for row in summary.iter_rows(min_row=2, min_col=5, max_col=7):
        for cell in row:
            cell.number_format = "0.00"
    wb.save(out_path)


if __name__ == "__main__":
    export_to_excel()
    print("The invoices excel file has created !")
