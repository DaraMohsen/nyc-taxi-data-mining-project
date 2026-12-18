# NYC Yellow Taxi Predictive Analytics

Business Intelligence & Data Mining | Supervised machine learning

## Research objective
Estimate taxi trip duration at pickup (regression), and flag trips expected to last more than 30 minutes (classification). Investigate whether detailed zone and route features add predictive value. The intended destination is assumed known; recorded drop-off zone is its historical proxy. Actual distance, actual fare, drop-off time and outcome are never predictive inputs.

## Status
The official data sources were identified and the notebook logic was smoke-tested end to end on a temporary artificial software-test fixture that is NOT included. Direct data downloads were blocked in the development environment. **No real trip sample or real evaluation results are included yet.** Run the downloader and both notebooks locally to generate genuine results. Do not submit before checking the results and writing your own observations.

## Run locally in VS Code (Windows PowerShell)
1. Extract the ZIP; open the inner `nyc_taxi_project` folder (the one containing the notebooks, downloader and requirements.txt) via File > Open Folder. Install the Microsoft Python and Jupyter extensions only if not already installed.
2. Open Terminal > New Terminal. If you already have a Python 3.12 virtual environment you can use it, or create a new project environment using the existing uv installation. These commands are for the latter option; run them one by one from the project root:

```powershell
& "$env:USERPROFILE\.local\bin\uv.exe" venv --python 3.12 .venv
& "$env:USERPROFILE\.local\bin\uv.exe" pip install --python .venv\Scripts\python.exe -r requirements.txt
.\.venv\Scripts\python.exe download_data.py
```

The downloader uses the official TLC monthly Parquet files for Jan–Mar 2024, samples 20,000 rows per file (60,000 raw rows) and downloads the taxi zone lookup. Internet and sufficient disk space are required; full files remain in `data/monthly_cache` and are not intended for GitHub. If download is blocked, manually save the three monthly Parquet files from the official TLC page in `data/monthly_cache` under their original filenames, save `taxi_zone_lookup.csv` in `data`, and rerun the downloader. Do not rename the data files.

3. In VS Code open `01_regression_taxi_duration.ipynb`, choose Select Kernel > Python Environments > `.venv` (Python 3.12), click Run All, inspect every output for errors, and save. Repeat for `02_classification_long_trips.ipynb`. Model training may take several minutes depending on the laptop. Do not select Python 3.15 or a global interpreter.
4. Inspect section 10 of both notebooks. The generated summaries report real scores and baseline comparisons. Add your own observations from EDA and the rush-hour case study, and put your own name in both title cells. Save and review the limitations. The included study guide does not contain invented numerical results.
5. Upload the notebooks (with executed outputs), `download_data.py`, `requirements.txt`, `.gitignore`, README, and the `data` folder **excluding monthly_cache** to GitHub. Check file sizes and access. Never upload `.venv`. The study guide is optional. Record in VS Code locally using Microsoft Teams, camera on, in a natural conversational style. Submit both the repository and recording links as required by the assignment. Follow any course disclosure rules for AI-assisted coding.

## Data files after downloading / execution
- `taxi_trips_sample.csv`: raw sampled trip rows and original source month
- `taxi_zone_lookup.csv`: official geographic lookup
- `source_manifest.json`: download URLs, sample seeds, source counts, hashes
- `cleaned_trips.csv`: cleaned data and engineered features
- `regression_metrics.csv`, `classification_metrics.csv`: test results
- `regression_predictions.csv`, `classification_predictions.csv`: selected model predictions
- `SOURCES.md`: provenance and sampling details

## Experimental design
Three months of 2024 yellow taxi trips, sample sizes equal by month. Jan/Feb final training and March final testing; expanding chronological validation (Jan 22 and Feb 8 cutoffs) selects among two linear/logistic feature configurations and two random forest depths. Preprocessing is fitted within each fold. Both global and smoothed route-history baselines use training records only. Long trips mean >30 minutes, not delays against an ETA. Scope: trips lasting 1–120 minutes with recognized zones. All excluded fields and limitations are explained in the notebooks.

Official sources: https://data.cityofnewyork.us/Transportation/2024-Yellow-Taxi-Trip-Data/rwwi-khbc and https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page
