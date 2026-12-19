# Task 01 – Parse Invoice CSV

## Project Overview

This project was developed as part of my Python Developer Internship at Swynex Technologies.

The purpose of this project is to read invoice records from a CSV file, convert values into appropriate Python data types, identify malformed rows, and record errors in a log file.

## Technologies Used

- Python 3
- CSV module
- Logging module
- Decimal module
- Visual Studio Code

## Project Files

- `invoice_parser.py` – Main Python parser.
- `practice-data.csv` – Original invoice dataset.
- `data-dictionary.csv` – Field definitions.
- `processed_invoices.csv` – Successfully processed records.
- `invoice_errors.log` – Error log.
- `test-invalid.csv` – Synthetic invalid-data test file.

## Data Types Used

| Field | Python data type |
|---|---|
| invoice_id | str |
| date | date |
| customer_code | str |
| quantity | int |
| unit_price | Decimal |
| tax_rate | Decimal |

## How to Run

1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

`python invoice_parser.py`

To test another input file:

`python invoice_parser.py test-invalid.csv`

## Validation Results

| Test | Expected result | Observed result |
|---|---|---|
| Normal input | 160 successful, 0 failed | 160 successful, 0 failed |
| Invalid quantity | 0 successful, 1 failed | 0 successful, 1 failed |
| Missing input file | File-not-found error | File-not-found error |

## Assumptions

- CSV headers must match the expected six fields.
- Dates must use YYYY-MM-DD format.
- Quantity must be an integer.
- Unit price and tax rate must be valid finite decimal numbers.
- All six fields must be present and non-empty.

## Limitations

- No business-specific numeric limits were provided.
- Currency and tax-rate units were not specified.
- The parser does not calculate invoice totals.
- Duplicate invoice IDs are not currently checked.

## Conclusion

The parser successfully processed all 160 records in the supplied practice dataset. It also identified an invalid quantity and handled a missing input file.

This project demonstrates CSV processing, explicit data types, error handling, logging, and basic validation using Python.