# Task 1 — Data Cleaning and Preprocessing
**DataX Labs Data Analyst Internship**

## Overview
This repository contains all deliverables for Task 1: cleaning and preprocessing a raw dataset using Python (Pandas).

**Dataset:** Customer Personality Analysis (modelled on Kaggle dataset, injected with real-world data quality issues for practice)

---

## Files
| File | Description |
|------|-------------|
| `customer_personality_raw.csv` | Original raw dataset (215 rows, 14 columns) with injected issues |
| `customer_personality_cleaned.csv` | Final cleaned dataset (207 rows, 14 columns, 0 nulls) |
| `clean_dataset.py` | Full Python cleaning script with step-by-step comments |
| `Task1_DataCleaning_Report.docx` | Summary report + all 8 interview question answers |
| `README.md` | This file |

---

## Data Issues Found & Fixed

| Issue | Details | Fix Applied |
|-------|---------|-------------|
| **Duplicates** | 8 exact duplicate rows | `drop_duplicates()` |
| **Missing values** | 145+ null cells across 8 columns | Mode/median imputation per column |
| **Inconsistent Gender** | 8 variants: Male, male, M, MALE, F, Female... | Mapped to canonical Male/Female |
| **Inconsistent Marital Status** | SINGLE, married, Married, etc. | Title-cased to uniform values |
| **Invalid Age** | 5 values outside 18–100 (e.g., -5, 999) | Replaced with valid-row median (45) |
| **Negative Income** | 4 negative entries (e.g., -99999) | Set to NaN → imputed with median |
| **Country code formatting** | 'CA.', 'us', 'SP ' etc. | Stripped, uppercased |
| **Mixed date formats** | 4 formats: YYYY-MM-DD, DD/MM/YYYY, Month DD YYYY | Parsed with pd.to_datetime(), re-formatted to dd-mm-yyyy |
| **Column names** | Mixed case, spaces | Lowercased, underscores |
| **Data types** | Age/income/spending stored as floats | Cast to int |

---

## How to Run

```bash
# Install dependency
pip install pandas numpy

# Generate raw dataset
python create_and_clean.py

# Run cleaning pipeline
python clean_dataset.py
```

**Before:** 215 rows, 145 nulls, 8 duplicates, 4+ inconsistencies  
**After:** 207 rows, 0 nulls, 0 duplicates, fully standardised

---

## Tools Used
- Python 3.12
- pandas
- numpy
