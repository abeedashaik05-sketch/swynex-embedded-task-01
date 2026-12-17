
import csv
from datetime import datetime

INPUT_FILE = "practice-data.csv"
OUTPUT_FILE = "validation-results.csv"

REQUIRED_FIELDS = [
    "sample_id",
    "timestamp",
    "sensor",
    "value",
    "threshold",
    "status"
]

ALLOWED_SENSORS = {"voltage", "current", "temperature"}
ALLOWED_STATUSES = {"open", "pending", "closed"}

def validate_record(record):
    errors = []

    # Check required fields
    for field in REQUIRED_FIELDS:
        if not record.get(field, "").strip():
            errors.append(f"Missing {field}")

    # Check timestamp format
    try:
        datetime.fromisoformat(
            record["timestamp"].replace("Z", "+00:00")
        )
    except (ValueError, KeyError):
        errors.append("Invalid timestamp")

    # Check sensor name
    if record.get("sensor", "").strip() not in ALLOWED_SENSORS:
        errors.append("Invalid sensor")

    # Check numeric values
    for field in ["value", "threshold"]:
        try:
            float(record[field])
        except (ValueError, KeyError):
            errors.append(f"Invalid numeric {field}")

    # Check status
    if record.get("status", "").strip() not in ALLOWED_STATUSES:
        errors.append("Invalid status")

    return errors

with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    missing_columns = [
        field for field in REQUIRED_FIELDS
        if field not in (reader.fieldnames or [])
    ]

    if missing_columns:
        print("ERROR: Missing columns:", missing_columns)
    else:
        valid_count = 0
        invalid_count = 0
        results = []

        for row_number, record in enumerate(reader, start=2):
            errors = validate_record(record)

            if errors:
                invalid_count += 1
                result = "INVALID"
                error_message = ", ".join(errors)
            else:
                valid_count += 1
                result = "VALID"
                error_message = ""

            results.append({
                "row_number": row_number,
                "sample_id": record.get("sample_id", ""),
                "result": result,
                "errors": error_message
            })

            print(f"Row {row_number}: {result}" +
                  (f" - {error_message}" if errors else ""))

        with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as output_file:
            fieldnames = ["row_number", "sample_id", "result", "errors"]
            writer = csv.DictWriter(output_file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(results)

        print("\n--- VALIDATION SUMMARY ---")
        print("Valid records:", valid_count)
        print("Invalid records:", invalid_count)
        print("Results saved to:", OUTPUT_FILE)


