import csv
import json
import logging
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)


def read_csv_safe(filepath, required_fields=None):
    """Read a CSV file safely, log bad rows, and close the file automatically."""
    valid_rows = []
    path = Path(filepath)

    with open(path, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row_num, row in enumerate(reader, start=2):
            # Extra columns
            if None in row:
                logger.warning("CSV row %d skipped (extra columns): %s", row_num, row)
                continue

            # Missing or empty values
            fields = required_fields or list(row.keys())
            missing = [k for k in fields if row.get(k) is None or str(row.get(k)).strip() == ""]
            if missing:
                logger.warning("CSV row %d skipped (missing %s): %s", row_num, missing, row)
                continue

            valid_rows.append({k: v.strip() for k, v in row.items() if isinstance(v, str)})

    logger.info("Loaded %d valid rows from %s", len(valid_rows), path.name)
    return valid_rows


def read_json_safe(filepath, required_fields=None):
    """Read a JSON file safely, log bad records, and close the file automatically."""
    valid_records = []
    path = Path(filepath)

    try:
        with open(path, mode="r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as exc:
        logger.error("Invalid JSON in %s: %s", path.name, exc)
        return valid_records

    if not isinstance(data, list):
        logger.warning("Expected a list in %s, got %s", path.name, type(data).__name__)
        return valid_records

    for idx, record in enumerate(data, start=1):
        if not isinstance(record, dict):
            logger.warning("JSON record %d skipped (not an object): %s", idx, record)
            continue

        if required_fields:
            missing = [k for k in required_fields if k not in record or record[k] is None or str(record[k]).strip() == ""]
            if missing:
                logger.warning("JSON record %d skipped (missing %s): %s", idx, missing, record)
                continue

        valid_records.append(record)

    logger.info("Loaded %d valid records from %s", len(valid_records), path.name)
    return valid_records


def write_cleaned_json(records, output_path):
    """Write cleaned records to a JSON file and close it automatically."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, mode="w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)

    logger.info("Wrote %d cleaned records to %s", len(records), path)