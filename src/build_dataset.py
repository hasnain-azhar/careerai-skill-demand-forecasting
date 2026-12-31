"""Turn the combined Jooble data into the columns of proposal Section 5.1."""
import re
import pandas as pd

SKILLS = ["python", "java", "javascript", "typescript", "react", "angular", "node.js", "php",
          "laravel", "django", "flutter", "android", "ios", ".net", "c#", "c++", "sql", "mysql",
          "mongodb", "html", "css", "wordpress", "aws", "azure", "docker", "kubernetes", "linux",
          "git", "excel", "power bi", "tableau", "machine learning", "deep learning", "seo",
          "photoshop", "illustrator", "figma", "autocad", "quickbooks", "accounting",
          "communication"]


def skills(text):
    found = [s for s in SKILLS if re.search(rf"(?<![\w.]){re.escape(s)}(?![\w+#])", text)]
    return ", ".join(found)


def experience(text):
    m = re.search(r"(\d{1,2}(?:\s*(?:-|to)\s*\d{1,2})?)\s*\+?\s*(?:years?|yrs?)\b[^.]{0,25}experience", text)
    return m.group(1) if m else ""


def education(text):
    levels = [("PhD", r"\bph\.?d\b"), ("Master", r"\bmaster'?s\b|\bmba\b|\bmcs\b"),
              ("Bachelor", r"\bbachelor'?s?\b|\bbscs\b|\bbba\b"),
              ("Intermediate", r"\bintermediate\b(?=.{0,20}(education|qualification))")]
    return next((name for name, pattern in levels if re.search(pattern, text)), "")


d = pd.read_csv("data/processed/jooble_combined.csv", dtype=str).fillna("")
text = (d["title"] + ". " + d["snippet"]).str.lower()

out = pd.DataFrame({
    "job_title": d["title"],
    "job_category": d["keyword"],          # the search title that found the job
    "company_name": d["company"],
    "city": d["location"],
    "experience_required": text.map(experience),
    "salary_range": d["salary"],
    "employment_type": d["type"],
    "education_level": text.map(education),
    "posting_date": d["updated"].str[:10],  # Jooble's 'last updated' date
    "skills_list": text.map(skills),
    "source_platform": "Jooble (" + d["source"].replace("", "unknown") + ")",
})
out.to_csv("data/processed/careerai_dataset.csv", index=False, encoding="utf-8-sig")

print("Rows:", len(out))
print("Percent filled in each column:")
print((out.ne("").mean() * 100).round().astype(int).to_string())
print("\nOriginal sites:")
print(d["source"].value_counts().head(8).to_string())
