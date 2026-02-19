import pandas as pd

# file path
path = r"D:/python_clean_EDUC_india/1699460825-wide_2023_sept.csv"

# read
df = pd.read_csv(path, low_memory=False)

# filter India
india_df = df[df["country"] == "India"].copy()

# columns you want to keep (only keep those that exist)
group_cols = ["country", "year", "category", "wealth", "sex", "location", "region", "religion", "ethnicity"]

indicators = [
    "edu0_prim",
    "eduout_prim",
    "eduout_lowsec",
    "trans_prim",
    "comp_lowsec_v2",
    "trans_lowsec",
    "comp_upsec_v2",
    "literacy_1524",
]

value_cols = [f"{x}_m" for x in indicators]
n_cols     = [f"{x}_no" for x in indicators]

keep_cols = [c for c in (group_cols + value_cols + n_cols) if c in india_df.columns]
india_df = india_df[keep_cols].copy()

# turn indicator columns into numeric
for c in value_cols + n_cols:
    if c in india_df.columns:
        india_df[c] = pd.to_numeric(india_df[c], errors="coerce")

# convert proportions to percent for the *_m columns
for c in value_cols:
    if c in india_df.columns:
        mask = india_df[c].notna() & (india_df[c] <= 1)
        india_df.loc[mask, c] = india_df.loc[mask, c] * 100

# save
out_path = r"D:\python_clean_EDUC_india\india_wide_for_plots.csv"
india_df.to_csv(out_path, index=False)

print("Saved:", out_path)
print("Rows:", len(india_df), "Cols:", len(india_df.columns))
print("Top categories:")
print(india_df["category"].value_counts().head(15))
