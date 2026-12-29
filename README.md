# Invoice Automation

A Python tool that reads invoice images with OCR, extracts the key fields, checks that the totals add up, and stores the results.

## Demo

[Watch the 37-second demo](demo.mp4) — upload an invoice photo, OCR extracts the data, a wrong total is flagged for review, and the result is exported to Excel.

## Features
- Text extraction from JPG and PNG invoices using Tesseract
- Field parsing with regular expressions (vendor, number, date, currency, items, tax, discount, total)
- Total validation that flags invoices for review
- FastAPI upload endpoint
- SQLite storage with duplicate protection
- Excel export with flagged invoices highlighted in red

## Tech Stack
Python, FastAPI, Pydantic, pytesseract, Pillow, SQLite, openpyxl, pytest

## Setup
1. Install Tesseract OCR.
2. Set the `TESSERACT_CMD` environment variable to the path of the Tesseract program.
3. Install the dependencies:

       pip install fastapi uvicorn python-multipart pydantic pytesseract pillow openpyxl pytest

## Usage

### 1. Start the API

```bash
uvicorn api:app --reload
```

Open http://127.0.0.1:8000/docs, choose `POST /api/invoices/upload`, click **Try it out**, and upload a JPG or PNG invoice.

### 2. Read the response

- `success`: `true` if the invoice was saved, `false` if it already exists
- `needs_review`: `true` if the totals don't add up
- `invoice`: the extracted fields and items

### 3. Export to Excel

```bash
python excel_export.py
```

This creates `invoices.xlsx`, with invoices that need review highlighted in red.

### 4. List invoices that need review

```bash
python database.py
```

### 5. Run the tests

```bash
pytest
```

## License

See the [LICENSE](LICENSE) file.
