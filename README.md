# careerai-skill-demand-forecasting
CS4135 Data Science Technologies semester project: forecasting skill demand spikes in the Pakistani job market (Group 19)

## Data collection
Source permissions: `docs/source_check.md`. No site is scraped without permission.

## Run
    pip install -r requirements.txt
    python src/prepare_data.py data/raw/<file>.csv --source rozee_2024_kaggle

Output: `data/processed/jobs.csv` and a summary of rows, missing fields and weeks covered.
