# Sensor Monitor – Interface Validation

## 1. Project Overview
This project defines and validates a virtual sensor data interface for a simulated sensor monitoring system.

## 2. Input Files
- practice-data.csv
- data-dictionary.csv

## 3. Required Fields
- sample_id
- timestamp
- sensor
- value
- threshold
- status

## 4. Validation Rules
- Check all required fields.
- Validate ISO 8601 timestamp format.
- Check allowed sensor names.
- Check numeric values for value and threshold.
- Check allowed status values.

## 5. Validation Test Cases
- T01: Normal input – Passed.
- T02: Missing sample_id – Passed.
- T03: Invalid status – Passed.

## 6. Execution
Run the following command in the working folder:

python sensor_validator.py

## 7. Output
The program generates validation-results.csv containing the row number, sample ID, validation result and error details.

## 8. Assumptions and Limitations
- Sensor names and status values are provisionally based on the supplied practice data.
- Physical units for value and threshold are not specified in the data dictionary.
- The project uses synthetic practice data only.
- This is a basic file-based validation program, not a real-time sensor monitoring system.