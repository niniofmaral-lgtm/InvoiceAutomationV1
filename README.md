# Invoice Automation

A Python tool that reads invoice images with OCR, extracts the key fields, checks that the totals add up, and stores the results.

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
