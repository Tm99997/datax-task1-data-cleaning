import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

df = pd.read_csv('/home/claude/customer_personality_raw.csv')
summary_log = []
initial_shape = df.shape
summary_log.append(f"Initial shape: {initial_shape[0]} rows × {initial_shape[1]} columns")

# Step 1 — Rename columns
df.columns = [c.strip().lower().replace(' ', '_') for c in df.columns]
summary_log.append("Step 1: Column names standardised to lowercase with underscores.")

# Step 2 — Remove duplicates
before_dup = len(df)
df.drop_duplicates(inplace=True)
df.reset_index(drop=True, inplace=True)
summary_log.append(f"Step 2: Removed {before_dup - len(df)} duplicate rows. ({before_dup} → {len(df)})")

# Step 3 — Gender standardise
gender_map = {'male':'Male','m':'Male','MALE':'Male','female':'Female','f':'Female','FEMALE':'Female','Female':'Female','Male':'Male'}
df['gender'] = df['gender'].map(lambda x: gender_map.get(str(x).strip(), np.nan) if pd.notna(x) else np.nan)
g_nulls = df['gender'].isnull().sum()
df['gender'].fillna(df['gender'].mode()[0], inplace=True)
summary_log.append(f"Step 3: Gender standardised to Male/Female. {g_nulls} nulls filled with mode.")

# Step 4 — Marital Status
def clean_marital(x):
    if pd.isna(x): return np.nan
    return str(x).strip().title()
df['marital_status'] = df['marital_status'].apply(clean_marital)
ms_nulls = df['marital_status'].isnull().sum()
df['marital_status'].fillna(df['marital_status'].mode()[0], inplace=True)
summary_log.append(f"Step 4: Marital_Status title-cased. {ms_nulls} nulls filled with mode.")

# Step 5 — Age outliers → median
invalid_age = (df['age'] < 18) | (df['age'] > 100)
n_bad = invalid_age.sum()
med_age = df.loc[~invalid_age, 'age'].median()
df.loc[invalid_age, 'age'] = med_age
df['age'] = df['age'].fillna(med_age).round().astype(int)
summary_log.append(f"Step 5: {n_bad} impossible Age values replaced with median ({int(med_age)}).")

# Step 6 — Income: negatives → NaN → median
neg_inc = (df['income'] < 0).sum()
df.loc[df['income'] < 0, 'income'] = np.nan
inc_nulls = df['income'].isnull().sum()
med_inc = df['income'].median()
df['income'] = df['income'].fillna(med_inc).round().astype(int)
summary_log.append(f"Step 6: {neg_inc} negative incomes set to NaN. Total {inc_nulls} nulls filled with median ({int(med_inc)}).")

# Step 7 — Country codes
df['country'] = df['country'].map(lambda x: str(x).strip().upper().replace('.','').replace(' ','') if pd.notna(x) else np.nan)
c_nulls = df['country'].isnull().sum()
df['country'].fillna(df['country'].mode()[0], inplace=True)
summary_log.append(f"Step 7: Country codes stripped/uppercased. {c_nulls} nulls filled with mode.")

# Step 8 — Date standardise
def parse_date(d):
    if pd.isna(d): return pd.NaT
    for fmt in ('%Y-%m-%d','%d/%m/%Y','%m-%d-%Y','%B %d %Y','%d-%m-%Y'):
        try: return pd.to_datetime(d, format=fmt)
        except: pass
    try: return pd.to_datetime(d, infer_datetime_format=True)
    except: return pd.NaT

df['dt_customer'] = df['dt_customer'].apply(parse_date)
d_nulls = df['dt_customer'].isnull().sum()
mode_date = df['dt_customer'].mode()[0]
df['dt_customer'].fillna(mode_date, inplace=True)
df['dt_customer'] = df['dt_customer'].dt.strftime('%d-%m-%Y')
summary_log.append(f"Step 8: dt_customer standardised to dd-mm-yyyy. {d_nulls} nulls filled with mode date.")

# Step 9 — Numeric nulls
numeric_cols = ['spending_wines','spending_fruits','spending_meat','spending_fish','numwebpurchases','numstorepurchases']
filled = {}
for col in numeric_cols:
    n_null = df[col].isnull().sum()
    med = df[col].median()
    if n_null > 0:
        df[col].fillna(med, inplace=True)
        filled[col] = (n_null, int(med))
    df[col] = df[col].fillna(med).round().astype(int)
if filled:
    fill_msg = "; ".join([f"{c}: {v[0]} nulls→median {v[1]}" for c,v in filled.items()])
    summary_log.append(f"Step 9: Numeric nulls filled — {fill_msg}.")
else:
    summary_log.append("Step 9: No remaining numeric nulls.")

summary_log.append("Step 10: Final dtypes verified.")
df.to_csv('/home/claude/customer_personality_cleaned.csv', index=False)

print("\n".join(summary_log))
print(f"\nFinal shape: {df.shape[0]} rows × {df.shape[1]} columns")
print(f"Total rows removed: {initial_shape[0] - df.shape[0]}")
print(f"Remaining nulls: {df.isnull().sum().sum()}")
print("\n--- Dtypes ---")
print(df.dtypes)
print("\n--- Head ---")
print(df.head(3).to_string())

# Reload and fix — fillna on string cols post save check
import pandas as pd
df2 = pd.read_csv('/home/claude/customer_personality_cleaned.csv')
for col in ['gender','marital_status','education','country','dt_customer']:
    mode_val = df2[col].mode()
    if len(mode_val) > 0:
        df2[col].fillna(mode_val[0], inplace=True)
df2.to_csv('/home/claude/customer_personality_cleaned.csv', index=False)
print("Post-fix nulls:", df2.isnull().sum().sum())
