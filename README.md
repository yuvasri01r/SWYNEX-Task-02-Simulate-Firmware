# SWYNEX Embedded Systems Internship — Task 02: Simulate Firmware

## Project objective
Implement a local simulated sensor read and threshold-state logic using the supplied fictional practice data.

## Files
- `practice-data.csv` — original supplied practice input (24 records, 6 fields).
- `data-dictionary.csv` — supplied field descriptions.
- `validation-template.csv` — original blank validation template.
- `simulator.py` — Python simulator.
- `working-output.csv` — generated output after running the simulator.
- `validation-results.csv` — completed results from the three checks performed for this package.
- `evidence/` — text logs documenting the observed command output for each check.

## Requirements
Python 3 is required. No third-party packages are needed.

## Run
Open PowerShell in this folder and execute:

```powershell
python simulator.py practice-data.csv working-output.csv
```

If `python` is not recognized, try:

```powershell
py simulator.py practice-data.csv working-output.csv
```

## Logic
For each row, the program uses the supplied `value` as the simulated sensor reading:
- If `value >= threshold`, `threshold_state` is `ALERT`.
- If `value < threshold`, `threshold_state` is `NORMAL`.

The original six input columns are preserved. Two columns are added: `simulated_read` and `threshold_state`.

## Input fields
The input fields are `sample_id`, `timestamp`, `sensor`, `value`, `threshold`, and `status`. See `data-dictionary.csv` for the supplied descriptions. The sample values are fictional practice data.

## Validation
Three cases are documented in `validation-results.csv`:
1. Normal input: process the supplied 24-record CSV.
2. Missing input: run with a filename that does not exist; the simulator should report a clear error.
3. Constraint violation: a non-numeric `value` should be rejected with a line-specific error.

The `evidence/` folder contains the observed output logs for these checks. Re-run the commands locally if you need screenshots of your own execution environment. Do not claim a test passed if your own re-run produces a different result.

## Assumptions and limitations
- The supplied practice dataset is synthetic and is not a real sensor feed.
- The simulator uses the provided `value` and `threshold`; it does not connect to physical hardware.
- Threshold equality is treated as `ALERT` (`>=`).
- Numeric readings are parsed as floating-point numbers.
- The program rejects missing required columns, missing sample identifiers/sensor names, non-numeric readings or thresholds, and empty data rows.
- The supplied `status` field is preserved and is not overwritten by the simulated threshold state.

## Reproducibility
Keep all files in the same folder. Run the command shown above from that folder. The generated `working-output.csv` is a separate output; the original practice input remains unchanged.
