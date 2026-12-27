from fastapi import FastAPI, UploadFile, HTTPException
from ocr_extract import read_text, parse_fields, parse_items
import tempfile
from models import Invoice
import os
from database import save_invoice

app = FastAPI()


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/api/invoices/upload")
async def upload_invoice(file: UploadFile):
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in (".jpg", ".jpeg", ".png"):
        raise HTTPException(
            status_code=400, detail="Only JPG or PNG images are allowed")
    content = await file.read()
    with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as temp_file:
        temp_file.write(content)
        temp_file_path = temp_file.name
    try:
        text = read_text(temp_file_path)
    finally:
        os.unlink(temp_file_path)
    fields = parse_fields(text)
    fields["discount"] = fields["discount"] or "0.00"
    for key in ("tax", "discount", "total"):
        if fields[key]:
            fields[key] = fields[key].replace(",", "")
    try:
        invoice = Invoice(**fields, items=parse_items(text))
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid invoice: {e}")
    success = save_invoice(invoice)
    return {
        "success": success,
        "needs_review": not invoice.check_total(),
        "invoice": invoice,
    }
