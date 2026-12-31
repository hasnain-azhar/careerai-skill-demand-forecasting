# Data Collection

## Sources
| Source | Finding | Decision |
|---|---|---|
| Mustakbil.com | Terms ban automated data extraction | Not scraped |
| Indeed Pakistan | Restricts automated access | Not scraped |
| Rozee.pk | Terms ban scraping profiles and restrict copying; permission for job listings unclear; robots.txt not checked | Not scraped |
| Jooble Pakistan | Official REST API with a registered key | Used as the replacement source |

## Method
A Python script sent keyword searches for jobs in Pakistan to the Jooble API, with up to 3 result pages per keyword and a 2-second delay between requests. We searched 62 job titles in three batches (12, 20 and 30) on 30 and 31 December 2026. Email addresses and common Pakistani mobile number formats were removed before saving. Records were combined and duplicates removed by job ID, giving 2,733 records.

A second script created the 11 features listed in Section 5.1 of the proposal. Experience, education and skills were extracted from the title and short description using pattern matching.

## Completeness
| Feature | Filled |
|---|---|
| job_title, job_category, city, posting_date, source_platform | 100% |
| company_name | 98% |
| employment_type | 47% |
| skills_list | 24% |
| experience_required | 4% |
| salary_range, education_level | 2% |

## Original sites reported by Jooble (largest)
jobleads.com 1,115; tivrin.com 476; mustakbil.com 266; workable.com 149; manatal.com 90. These records came through the Jooble API, not from scraping those sites.

## Limitations
- One collection channel, not several portals scraped directly.
- job_category is the search keyword, not a verified industry.
- posting_date is Jooble's "last updated" date.
- Dates are heavily weighted to recent weeks (79% of the first 760 records were dated December 2026), so weekly skill trends are not reliable.
- Descriptions are short, so many skills are missed.
- The same vacancy may appear under different IDs.
  
A public Rozee.pk dataset from Kaggle (zincly, 1,031 rows, no posting dates, not collected by us) is included only in careerai_dataset_all.csv (3,764 rows).
