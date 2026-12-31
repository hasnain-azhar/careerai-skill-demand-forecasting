# CareerAI: Skill Demand Forecasting in Pakistan
Group 19, CS4135: Hasnain Azhar (data collection), Kumail Ali (data and modelling), Aliyan Ahmad (deployment).

## Data collection
Run these from the project folder:

    python -m pip install -r requirements.txt requests
    python src/collect_jooble.py
    python -c "import pandas as pd,glob; d=pd.concat([pd.read_csv(f,dtype=str) for f in glob.glob('data/raw/jooble_*.csv')]).drop_duplicates('id'); d.to_csv('data/processed/jooble_combined.csv',index=False,encoding='utf-8-sig'); print(len(d))"
    python src/build_dataset.py

`collect_jooble.py` asks for a Jooble Pakistan API key. Never commit the key.
Its `KEYWORDS` list currently holds the last of three search batches.

Output: `data/processed/careerai_dataset.csv` (2,733 rows, 11 columns).
See `docs/data_collection.md` for the method and limitations.
