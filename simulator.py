import csv
import sys
from pathlib import Path

REQUIRED_FIELDS = [
    "sample_id", "timestamp", "sensor", "value", "threshold", "status"
]

def simulate(input_file="practice-data.csv", output_file="working-output.csv"):
    input_path = Path(input_file)
    if not input_path.is_file():
        raise FileNotFoundError(f"Input file not found: {input_file}")

    with input_path.open("r", newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        if not reader.fieldnames:
            raise ValueError("Input CSV is empty or has no header.")

        missing = [field for field in REQUIRED_FIELDS if field not in reader.fieldnames]
        if missing:
            raise ValueError("Missing required columns: " + ", ".join(missing))

        output_rows = []
        for line_number, row in enumerate(reader, start=2):
            if not row.get("sample_id") or not row.get("sensor"):
                raise ValueError(f"Missing sample_id or sensor at line {line_number}")

            try:
                reading = float(row["value"])
                threshold = float(row["threshold"])
            except (TypeError, ValueError):
                raise ValueError(
                    f"Invalid numeric value or threshold at line {line_number}"
                )

            row["simulated_read"] = reading
            row["threshold_state"] = "ALERT" if reading >= threshold else "NORMAL"
            output_rows.append(row)

    if not output_rows:
        raise ValueError("Input contains no sensor records.")

    fields = REQUIRED_FIELDS + ["simulated_read", "threshold_state"]
    with Path(output_file).open("w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(target, fieldnames=fields)
        writer.writeheader()
        writer.writerows(output_rows)

    print("SIMULATOR EXECUTION SUCCESSFUL")
    print(f"Records processed: {len(output_rows)}")
    print(f"Output saved: {output_file}")
    print("Threshold logic: value >= threshold means ALERT; otherwise NORMAL.")

if __name__ == "__main__":
    input_name = sys.argv[1] if len(sys.argv) > 1 else "practice-data.csv"
    output_name = sys.argv[2] if len(sys.argv) > 2 else "working-output.csv"
    try:
        simulate(input_name, output_name)
    except (OSError, ValueError) as exc:
        print(f"SIMULATOR ERROR: {exc}")
        sys.exit(1)
