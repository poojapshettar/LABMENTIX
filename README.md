# Strava Fitness — End-to-End Project Template

## What this is
A ready-to-run project template for analyzing Strava-like fitness data.  
Place your dataset CSV files inside the `data/` directory (in the unzipped folder) and follow the instructions below.

## Project contents
- `data/` — Put your CSV files here (e.g., activities.csv, athletes.csv, routes.csv).
- `src/` — Python scripts:
  - `load_and_clean.py` — loads all CSVs in `data/`, inspects and performs basic cleaning.
  - `eda.py` — runs exploratory data analysis and saves summary CSV and plots to `outputs/`.
  - `modeling.py` — example clustering model (KMeans) on numeric features and saves results.
- `app.py` — Streamlit dashboard that lets you interactively explore the dataset and model outputs.
- `requirements.txt` — Python dependencies.
- `README.md` — this file.

## How to use
1. Unzip the project and place your dataset CSV files into the `data/` folder.
2. Create a Python virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/macOS
   venv\Scripts\activate    # Windows
   pip install -r requirements.txt
   ```
3. Run quick EDA and modeling scripts:
   ```bash
   python src/load_and_clean.py
   python src/eda.py
   python src/modeling.py
   ```
   Outputs will be saved to `outputs/` within the project folder.
4. Run the dashboard:
   ```bash
   streamlit run app.py
   ```
   Then open the local URL shown by Streamlit to view interactive charts.

## Notes
- The loader will read **all** CSV files in `data/`. It tries to auto-detect activity-like files but will gracefully handle any tabular CSV.
- If your files are in JSON/GPX/FIT format, you'll need to convert them to CSVs first.
- If you want, upload your CSVs here in the chat and I can run the scripts on them and return analysis.