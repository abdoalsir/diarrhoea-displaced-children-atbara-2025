"""
Project  : Diarrhoeal Disease Among Displaced Children in Displaced Camps
           in Atbara City, Sudan – 2025
Script   : Data Cleaning & Recoding
Author   : Abdulrahman Sirelkhatim
Date     : October 2025
Input    : 1_data/raw/raw_data.xlsx
Output   : 1_data/cleaned/cleaned_data.xlsx
"""

import pandas as pd
import numpy as np

RAW_PATH = "1_data/raw/raw_data.xlsx"
OUTPUT_PATH = "1_data/cleaned/cleaned_data.xlsx"

HYGIENE_ITEMS = ["HW_Before_Eat", "HW_After_Toilet", "Soap_Available", "Food_Hot_Fresh"]

df = pd.read_excel(RAW_PATH)

# Keep only children aged 7–12 (study inclusion criteria)
df["age"] = pd.to_numeric(df["age"], errors="coerce")
df = df[(df["age"] >= 7) & (df["age"] <= 12)].copy()
df.reset_index(drop=True, inplace=True)

# Standardize column names
df.rename(columns={"children": "num_children"}, inplace=True)

valid_genders = ["Male", "Female"]
df["Gender"] = df["Gender"].apply(lambda x: x if x in valid_genders else np.nan)

df["gender_num"] = df["Gender"].map({"Male": 1, "Female": 2})

df["school_num"] = df["School_Attend"].map(
    {"Yes (Attending)": 1, "No (Not Attending)": 0}
)

df["displacement_num"] = df["Duration_Displace"].map(
    {"< 3 Months": 1, "3-6 Months": 2, "> 6 Months": 3}
)

df["parent_edu_num"] = df["Parent_Education"].map(
    {"No Education": 1, "Primary": 2, "Secondary": 3, "Higher Education": 4}
)

df["episodes_num"] = df["Episodes_2Wk"].map(
    {"1 Time": 1, "2-3 Times": 2, "> 3 Times": 3}
)

df["water_source_num"] = (
    df["Water_Source"]
    .str.strip()
    .map({"Tankers": 1, "Well": 2, "River/Stream": 3, "Tap Water": 4, "Other": 5})
)

df["water_treated_num"] = df["Water_Treated"].map({"No": 0, "Yes": 1})

df["toilet_type_num"] = df["Toilet_Type"].map(
    {"Open Defecation": 1, "Pit Latrine": 2, "Shared Latrine": 3, "Flush Toilet": 4}
)

df["toilet_inarea_num"] = df["Toilet_InArea"].map({"No": 0, "Yes": 1})

df["waste_disposal_num"] = df["Waste_Disposal"].map(
    {"Dumped in Open": 1, "Burned": 2, "Buried": 3, "Collected by Services": 4}
)

df["stagnant_water_num"] = df["Stagnant_Water"].map({"No": 0, "Yes": 1})

df["treatment_rec_num"] = df["Treatment_Rec"].map({"No": 0, "Yes": 1})

df["food_prepared_num"] = df["Food_Prepared_By"].map(
    {"Parent": 1, "Sibling": 2, "Other Caregiver": 3}
)

# Hygiene item recoding (ordinal: Never=1, Sometimes=2, Always=3 for behaviour items; No=1, Yes=2 for binary)
df["hw_before_eat_num"] = df["HW_Before_Eat"].map(
    {"Never": 1, "Sometimes": 2, "Always": 3}
)
df["hw_after_toilet_num"] = df["HW_After_Toilet"].map(
    {"Never": 1, "Sometimes": 2, "Always": 3}
)
df["soap_available_num"] = df["Soap_Available"].map({"No": 1, "Yes": 2})
df["food_hot_fresh_num"] = df["Food_Hot_Fresh"].map({"No": 1, "Yes": 2})

# Composite Hygiene Index (mean of 4 items; higher = better hygiene)
hygiene_num_cols = [
    "hw_before_eat_num",
    "hw_after_toilet_num",
    "soap_available_num",
    "food_hot_fresh_num",
]
for col in hygiene_num_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["hygiene_index"] = df[hygiene_num_cols].mean(axis=1)


# Hygiene Index category (based on scale 1–3 compressed to 0.5–2.0 when items differ in max)
def hygiene_category(score):
    if pd.isna(score):
        return np.nan
    if score <= 1.5:
        return "Poor"
    if score <= 2.0:
        return "Moderate"
    return "Good"


df["hygiene_category"] = df["hygiene_index"].apply(hygiene_category)
df["hygiene_category_num"] = df["hygiene_category"].map(
    {"Poor": 1, "Moderate": 2, "Good": 3}
)

df.to_excel(OUTPUT_PATH, index=False)
print(f"Saved: {OUTPUT_PATH}")
print(f"Shape after age filter: {df.shape[0]} rows × {df.shape[1]} columns")
print(f"Diarrhoea prevalence: {df['DV_Diarrhea_Binary'].mean() * 100:.1f}%")
