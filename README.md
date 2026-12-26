# AI Customer Support Performance Log

Class XII Informatics Practices (065) project, AISSCE 2026–27.

The program reads 50 fictional customer support records from a CSV file, analyses
them with Pandas and draws five bar charts with Matplotlib. It does not use an AI
model or need an API key.

## Files

| File | What it is |
|---|---|
| `ai_customer_support_performance_basic.py` | The program exactly as printed in section 10 of the report |
| `project.py` | Same analysis, plus file checks and support for building a Windows `.exe` |
| `customer_support_data.csv` | The 50 sample records |
| `Project_Report.pdf` | The 14-page project report |
| `query_type_analysis.csv`, `charts/` | Output created by the program |
| `build_exe_windows.bat` | Builds `dist\project.exe` on Windows |

## Run it

1. Install Python 3 from https://www.python.org/downloads/
2. Open Command Prompt in this folder.
3. Run `py -m pip install pandas matplotlib`
4. Run `py ai_customer_support_performance_basic.py`

Each chart opens in its own window. **Close it to move on to the next one.**

## Build the Windows program (optional)

Double-click `build_exe_windows.bat`, then run `dist\project.exe`. Keep
`customer_support_data.csv` in the same folder as the `.exe`.

## Before submitting the report

- Fill in the blanks on pages 1 and 2 (name, class, roll number, school, teacher).
- Replace graphs 3 and 4 with `charts/03_average_response_time.png` and
  `charts/04_customer_ratings.png`. The ones in the PDF were drawn from slightly
  different data, so some bars do not match this CSV.
- Section 11.1 numbers its steps 13–17; they should be 1–5.
