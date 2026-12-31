# SWYNEX Task 2: Simulate firmware (Sensor monitor)

Simulates reading sensor samples and setting a threshold state. The data is fictional practice data.

## Files
- `practice-data.csv`: original input (copy the supplied file here, unchanged)
- `simulator.py`: simulator
- `test_simulator.py`, `test-log.txt`: tests on synthetic inputs and their result
- `validation-template.csv`: the three required validation cases
- `output.csv`: created when you run the simulator

## Setup and run
Needs Python 3 only.

    python simulator.py practice-data.csv output.csv
    python test_simulator.py

## Workflow
practice-data.csv -> read each row -> check value and threshold -> set state -> output.csv

## Input fields
sample_id (text), timestamp (ISO date/time), sensor, value, threshold, status.
The data dictionary gives no physical units for value or threshold.

## Assumptions and decisions
- value > threshold: ALERT. value <= threshold: NORMAL.
- Missing or non-numeric value or threshold: FAULT. Nothing is filled in.
- Missing or repeated sample_id: FAULT.
- The supplied `status` is kept as is; the result goes in `computed_state`.

## Limitations
- No real hardware, timing or sensor noise is simulated.
- No hysteresis, so a value near the threshold could switch state often.
- Each row is judged on its own; timestamps are not checked.
