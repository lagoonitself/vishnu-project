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
| `How_It_Works.pdf` | Step-by-step directions, how the code works, and likely viva questions |
| `Project_Report.docx`, `Project_Report.pdf` | The project report: Word version, and the same report as a fillable PDF |
| `query_type_analysis.csv`, `charts/` | Output created by the program |
| `Older_Reports/` | The original reports, for reference only. Do not submit these |
| `AI_Customer_Support_Project.zip` | All of the above in one download |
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

GitHub Actions also builds and tests the `.exe` on Windows whenever the code changes.

## Before submitting the report

Open either the Word or the PDF version, click each blank on pages 1 and 2 and type.
Then print it and get the certificate signed.
