"""Convert a raw job-postings CSV into the schema in the proposal (Section 5.1).
The raw file is never modified."""
import argparse, re, sys
from pathlib import Path
import pandas as pd

# target column -> possible names in source files (compared without spaces/punctuation)
ALIASES = {
    "job_title": ["jobtitle", "title"],
    "job_category": ["jobcategory", "category", "functionalarea", "industry"],
    "company_name": ["companyname", "company"],
    "city": ["city", "location", "joblocation"],
    "experience_required": ["experiencerequired", "experience", "minimumexperience"],
    "salary_range": ["salaryrange", "salary"],
    "employment_type": ["employmenttype", "jobtype"],
    "education_level": ["educationlevel", "education", "minimumeducation"],
    "posting_date": ["postingdate", "posteddate", "dateposted", "postedon"],
    "skills_list": ["skillslist", "skills", "requiredskills", "jobskills"],
}
PERSONAL = [r"[\w.+-]+@[\w-]+\.[\w.-]+",          # email
            r"\b\d{5}-\d{7}-\d\b",                # CNIC
            r"(?:\+92|\b0)3\d{2}[- ]?\d{7}\b"]    # mobile

def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--source", required=True)
    ap.add_argument("--out", default="data/processed/jobs.csv")
    a = ap.parse_args()

    raw = pd.read_csv(a.csv, dtype=str)
    cols = {norm(c): c for c in raw.columns}
    out, missing = pd.DataFrame(index=raw.index), []
    for target, names in ALIASES.items():
        match = next((cols[n] for n in names if n in cols), None)
        if match is None:
            missing.append(target)
            out[target] = pd.NA
        else:
            out[target] = raw[match].str.strip()
    out["source_platform"] = a.source
    for p in PERSONAL:
        out = out.replace(p, "", regex=True)

    before = len(out)
    out = out.drop_duplicates()
    dates = pd.to_datetime(out["posting_date"], errors="coerce", format="mixed")
    out["posting_date"] = dates.dt.strftime("%Y-%m-%d")

    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(a.out, index=False)

    print("Source columns:", list(raw.columns))
    print(f"Rows: {before} -> {len(out)} after removing duplicates")
    print("Columns not found:", missing or "none")
    print("Rows with a valid date:", int(dates.notna().sum()))
    if dates.notna().any():
        print("Date range:", dates.min().date(), "to", dates.max().date())
        print("Distinct weeks:", dates.dt.to_period("W").nunique())

if __name__ == "__main__":
    sys.exit(main())
