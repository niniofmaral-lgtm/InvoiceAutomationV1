import sqlite3
from models import Invoice


def save_invoice(invoice: Invoice, db_path: str = "invoices.db") -> bool:
    conn = sqlite3.connect(db_path)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS invoices (
            vendor_name TEXT,
            invoice_number TEXT,
            total TEXT,
            needs_review INTEGER,
            data TEXT,
            UNIQUE (vendor_name, invoice_number)
        )
    """)
    try:
        with conn:
            conn.execute(
                "INSERT INTO invoices VALUES (?, ?, ?, ?, ?)",
                (
                    invoice.vendor_name,
                    invoice.invoice_number,
                    str(invoice.total),
                    not invoice.check_total(),
                    invoice.model_dump_json(),
                ),
            )
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def get_review_list(db_path: str = "invoices.db") -> list:
    conn = sqlite3.connect(db_path)
    rows = conn.execute(
        "SELECT vendor_name,invoice_number,total "
        "FROM invoices "
        "WHERE needs_review=1 "
    ).fetchall()
    conn.close()
    return rows


if __name__ == "__main__":
    for vendor, number, total in get_review_list():
        print(vendor, number, total)
