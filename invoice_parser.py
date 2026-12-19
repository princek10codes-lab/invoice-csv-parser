
import csv
import logging
import sys
from datetime import date
from decimal import Decimal, InvalidOperation


# Expected CSV columns
EXPECTED_COLUMNS = [
    "invoice_id",
    "date",
    "customer_code",
    "quantity",
    "unit_price",
    "tax_rate"
]

# Input and output filenames
INPUT_FILE = sys.argv[1] if len(sys.argv) > 1 else "practice-data.csv"
OUTPUT_FILE = "processed_invoices.csv"
LOG_FILE = "invoice_errors.log"


# Configure error logging
logging.basicConfig(
    filename=LOG_FILE,
    filemode="w",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)


def convert_row(row):
    """Convert CSV values into the expected Python data types."""

    for column in EXPECTED_COLUMNS:
        if column not in row or row[column] is None:
            raise ValueError(f"Missing field: {column}")

        if not row[column].strip():
            raise ValueError(f"Empty field: {column}")

    invoice_id = str(row["invoice_id"])
    invoice_date = date.fromisoformat(row["date"])

    if invoice_date.isoformat() != row["date"]:
        raise ValueError("Date must use YYYY-MM-DD format")

    customer_code = str(row["customer_code"])
    quantity = int(row["quantity"])
    unit_price = Decimal(row["unit_price"])
    tax_rate = Decimal(row["tax_rate"])

    if not unit_price.is_finite() or not tax_rate.is_finite():
        raise ValueError("Price and tax rate must be finite numbers")

    return {
        "invoice_id": invoice_id,
        "date": invoice_date.isoformat(),
        "customer_code": customer_code,
        "quantity": quantity,
        "unit_price": str(unit_price),
        "tax_rate": str(tax_rate)
    }


def parse_invoice_csv():
    """Read, validate, convert and save invoice records."""

    processed = 0
    failed = 0

    try:
        with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            if reader.fieldnames is None:
                print("Error: Input CSV is empty or has no header.")
                logging.error("Input CSV is empty or has no header.")
                return

            if reader.fieldnames != EXPECTED_COLUMNS:
                print("Error: CSV columns do not match expected columns.")
                logging.error(
                    "Unexpected CSV headers: %s",
                    reader.fieldnames
                )
                return

            with open(
                OUTPUT_FILE, "w", newline="", encoding="utf-8"
            ) as output:

                writer = csv.DictWriter(
                    output,
                    fieldnames=EXPECTED_COLUMNS
                )
                writer.writeheader()

                for row_number, row in enumerate(reader, start=2):

                    try:
                        if None in row:
                            raise ValueError(
                                "Row contains extra CSV fields"
                            )

                        converted = convert_row(row)
                        writer.writerow(converted)
                        processed += 1

                    except (
                        ValueError,
                        TypeError,
                        InvalidOperation,
                        ArithmeticError
                    ) as error:

                        failed += 1
                        logging.error(
                            "Row %d failed: %s | Data: %s",
                            row_number,
                            error,
                            row
                        )

    except FileNotFoundError:
        print("Error: Input file not found:", INPUT_FILE)
        logging.error("Input file not found: %s", INPUT_FILE)
        return

    except OSError as error:
        print("File error:", error)
        logging.error("File error: %s", error)
        return

    print("\nInvoice CSV processing completed!")
    print("Successfully processed:", processed)
    print("Failed rows:", failed)
    print("Output file:", OUTPUT_FILE)
    print("Error log:", LOG_FILE)


if __name__ == "__main__":
    parse_invoice_csv()
