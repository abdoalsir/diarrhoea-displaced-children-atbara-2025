"""
Project  : Diarrhoeal Disease Among Displaced Children in Displaced Camps
           in Atbara City, Sudan – 2025
Script   : Figure Generation (all figures)
Author   : Abdulrahman Sirelkhatim
Date     : October 2025
Input    : 1_data/cleaned/cleaned_data.xlsx
Output   : 5_figures/ directory (PNG, 300 DPI)

Figures produced:
    fig01_gender_distribution.png
    fig02_school_attendance.png
    fig03_displacement_duration.png
    fig04_parent_education.png
    fig05_diarrhoea_prevalence.png
    fig06_diarrhoea_episodes.png
    fig07_treatment_modalities.png
    fig08_water_source.png
    fig09_toilet_type.png
    fig10_waste_disposal.png
    fig11_hygiene_index_categories.png
    fig12_diarrhoea_by_water_source.png
    fig13_diarrhoea_by_toilet_type.png
    fig14_diarrhoea_by_hygiene_index.png
    fig15_diarrhoea_by_parent_education.png
    fig16_hygiene_index_by_water_source.png
    fig17_continuous_vars_by_diarrhoea.png
    fig18_correlation_heatmap.png
    fig19_logistic_regression_forest_plot.png
"""

import warnings
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

warnings.filterwarnings("ignore")

DATA_PATH = "1_data/cleaned/cleaned_data.xlsx"
FIGURES_DIR = "5_figures/"

plt.rcParams["font.family"] = "Times New Roman"
plt.rcParams["font.size"] = 11
plt.rcParams["figure.dpi"] = 200

PALETTE = sns.color_palette("Set2")
BLUE = "#0077B6"
CONTRAST = [sns.color_palette("Set2")[0], sns.color_palette("Set2")[3]]


def save_fig(fig, filename):
    fig.savefig(FIGURES_DIR + filename, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {filename}")


def donut_pie(ax, counts, title):
    ax.pie(
        counts,
        labels=counts.index,
        autopct="%1.1f%%",
        colors=PALETTE,
        wedgeprops={"width": 0.6, "edgecolor": "white"},
        pctdistance=0.7,
        labeldistance=1.05,
    )
    ax.set_title(title, pad=12)


df = pd.read_excel(DATA_PATH)
n = len(df)


# Figures 1–4: Sociodemographic distributions
demo_configs = [
    ("Gender", "fig01_gender_distribution.png", "Gender Distribution"),
    ("School_Attend", "fig02_school_attendance.png", "School Attendance"),
    (
        "Duration_Displace",
        "fig03_displacement_duration.png",
        "Duration of Displacement",
    ),
    ("Parent_Education", "fig04_parent_education.png", "Parental Education Level"),
]
for col, filename, title in demo_configs:
    fig, ax = plt.subplots(figsize=(5, 5))
    counts = df[col].value_counts()
    donut_pie(ax, counts, f"{title} (N={n})")
    save_fig(fig, filename)


# Figure 5: Diarrhoea prevalence
fig, ax = plt.subplots(figsize=(5, 5))
counts = (
    df["DV_Diarrhea_Binary"].map({1: "Diarrhoea", 0: "No Diarrhoea"}).value_counts()
)
donut_pie(ax, counts, f"Diarrhoea Prevalence (N={n})\n74.4% Affected")
save_fig(fig, "fig05_diarrhoea_prevalence.png")


# Figure 6: Diarrhoea episode frequency
fig, ax = plt.subplots(figsize=(6, 4))
ep_order = ["1 Time", "2-3 Times", "> 3 Times"]
ep_counts = (
    df.loc[df["DV_Diarrhea_Binary"] == 1, "Episodes_2Wk"]
    .value_counts()
    .reindex(ep_order)
    .fillna(0)
)

plot_data = pd.Series(
    [df["DV_Diarrhea_Binary"].eq(0).sum()] + list(ep_counts.values),
    index=["0 Times"] + ep_order,
)
bars = ax.bar(plot_data.index, plot_data.values / n * 100, color=PALETTE[:4])
for bar in bars:
    h = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2, h + 0.5, f"{h:.1f}%", ha="center", fontsize=9
    )
ax.set_ylabel("Percentage of Children (%)")
ax.set_xlabel("Diarrhoeal Episodes in Past 2 Weeks")
ax.set_title(f"Frequency of Diarrhoeal Episodes (N={n})")
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
plt.tight_layout()
save_fig(fig, "fig06_diarrhoea_episodes.png")


# Figure 7: Treatment modalities
treatment_cols = {
    "Q10_ORS": "ORS",
    "Q10_Antibiotics": "Antibiotics",
    "Q10_Traditional": "Traditional/Herbal",
    "Q10_None": "No Treatment",
    "Q10_Other": "Other",
}
pcts = {label: df[col].mean() * 100 for col, label in treatment_cols.items()}
pcts = dict(sorted(pcts.items(), key=lambda x: x[1]))

fig, ax = plt.subplots(figsize=(7, 4))
bars = ax.barh(list(pcts.keys()), list(pcts.values()), color=BLUE)
for bar in bars:
    w = bar.get_width()
    ax.text(
        w + 0.3,
        bar.get_y() + bar.get_height() / 2,
        f"{w:.1f}%",
        va="center",
        fontsize=9,
    )
ax.set_xlabel("Percentage of Children (%)")
ax.set_title(f"Treatment Modalities for Diarrhoeal Episodes (N={n})")
ax.set_xlim(0, 50)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
plt.tight_layout()
save_fig(fig, "fig07_treatment_modalities.png")


# Figure 8: Water source distribution
fig, ax = plt.subplots(figsize=(5, 5))
counts = df["Water_Source"].str.strip().value_counts()
donut_pie(ax, counts, f"Household Water Source (N={n})")
save_fig(fig, "fig08_water_source.png")


# Figure 9: Toilet type distribution
fig, ax = plt.subplots(figsize=(5, 5))
counts = df["Toilet_Type"].value_counts()
donut_pie(ax, counts, f"Toilet Type (N={n})")
save_fig(fig, "fig09_toilet_type.png")


# Figure 10: Waste disposal distribution
fig, ax = plt.subplots(figsize=(5, 5))
counts = df["Waste_Disposal"].value_counts()
donut_pie(ax, counts, f"Household Waste Disposal (N={n})")
save_fig(fig, "fig10_waste_disposal.png")


# Figure 11: Hygiene index categories
fig, ax = plt.subplots(figsize=(5, 5))
hcat_order = ["Poor", "Moderate", "Good"]
counts = df["hygiene_category"].value_counts().reindex(hcat_order).dropna()
ax.pie(
    counts,
    labels=counts.index,
    autopct="%1.1f%%",
    colors=sns.color_palette("YlOrRd_r", 3),
    wedgeprops={"width": 0.6, "edgecolor": "white"},
    pctdistance=0.7,
    labeldistance=1.05,
)
ax.set_title(
    f"Hygiene Index Categories (N={n})\n"
    f"Mean = {df['hygiene_index'].mean():.2f} ± {df['hygiene_index'].std():.2f}"
)
save_fig(fig, "fig11_hygiene_index_categories.png")


# Helper: diarrhoea prevalence bar chart by category
def dep_bar(col, label_map, order, title, filename, p_label="", rotate=0):
    dep = (
        (df.groupby(col)["DV_Diarrhea_Binary"].mean() * 100)
        .rename(index=label_map)
        .reindex(order)
        .dropna()
    )
    fig, ax = plt.subplots(figsize=(7, 4))
    bars = ax.bar(dep.index, dep.values, color=PALETTE[: len(dep)])
    for bar in bars:
        h = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            h + 1,
            f"{h:.1f}%",
            ha="center",
            fontsize=9,
        )
    ax.set_ylabel("Diarrhoea Prevalence (%)")
    ax.set_title(f"{title}\n{p_label}")
    ax.set_ylim(0, 115)
    ax.tick_params(axis="x", rotation=rotate)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()
    save_fig(fig, filename)


# Figure 12: Diarrhoea by water source
dep_bar(
    "Water_Source",
    {s: s for s in df["Water_Source"].unique()},
    ["Tankers", "Well", "River/Stream", "Tap Water", "Other"],
    f"Diarrhoea Prevalence by Water Source (N={n})",
    "fig12_diarrhoea_by_water_source.png",
    "χ²=56.589, p<0.001",
    rotate=15,
)

# Figure 13: Diarrhoea by toilet type
dep_bar(
    "Toilet_Type",
    {s: s for s in df["Toilet_Type"].unique()},
    ["Open Defecation", "Pit Latrine", "Shared Latrine", "Flush Toilet"],
    f"Diarrhoea Prevalence by Toilet Type (N={n})",
    "fig13_diarrhoea_by_toilet_type.png",
    "χ²=32.779, p<0.001",
    rotate=15,
)

# Figure 14: Diarrhoea by hygiene index category
dep_bar(
    "hygiene_category",
    {s: s for s in ["Poor", "Moderate", "Good"]},
    ["Poor", "Moderate", "Good"],
    f"Diarrhoea Prevalence by Hygiene Index Category (N={n})",
    "fig14_diarrhoea_by_hygiene_index.png",
    "χ²=36.499, p<0.001, τ=−0.386",
)

# Figure 15: Diarrhoea by parent education
edu_map = {
    "No Education": "No Education",
    "Primary": "Primary",
    "Secondary": "Secondary",
    "Higher Education": "Higher Education",
}
dep_bar(
    "Parent_Education",
    edu_map,
    ["No Education", "Primary", "Secondary", "Higher Education"],
    f"Diarrhoea Prevalence by Parental Education (N={n})",
    "fig15_diarrhoea_by_parent_education.png",
    "χ²=11.791, p=0.008",
)


# Figure 16: Hygiene index by water source (Kruskal-Wallis)
fig, ax = plt.subplots(figsize=(7, 4))
water_groups = ["Tankers", "Well", "River/Stream", "Tap Water", "Other"]
data_by_water = [
    df.loc[df["Water_Source"].str.strip() == g, "hygiene_index"].dropna()
    for g in water_groups
]
ax.boxplot(
    data_by_water,
    labels=water_groups,
    patch_artist=True,
    boxprops=dict(facecolor="steelblue", alpha=0.6),
)
ax.set_ylabel("Hygiene Index Score")
ax.set_xlabel("Water Source")
ax.set_title(f"Hygiene Index by Water Source (N={n})\nH=30.179, p<0.001")
ax.tick_params(axis="x", rotation=15)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
plt.tight_layout()
save_fig(fig, "fig16_hygiene_index_by_water_source.png")


# Figure 17: Continuous variables by diarrhoea status (3-panel)
fig, axes = plt.subplots(1, 3, figsize=(14, 4))
continuous_vars = [
    ("age", "Age (years)", "t=−2.083, p=0.038"),
    ("num_children", "Number of Children\nper Household", "t=−6.742, p<0.001"),
    ("hygiene_index", "Hygiene Index Score", "t=5.840, p<0.001"),
]
for ax, (col, label, p_label) in zip(axes, continuous_vars):
    groups = [df.loc[df["DV_Diarrhea_Binary"] == v, col].dropna() for v in [0, 1]]
    ax.boxplot(
        groups,
        labels=["No Diarrhoea", "Diarrhoea"],
        patch_artist=True,
        boxprops=dict(facecolor="steelblue", alpha=0.6),
    )
    ax.set_ylabel(label)
    ax.set_title(f"{label}\n{p_label}")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
plt.tight_layout()
save_fig(fig, "fig17_continuous_vars_by_diarrhoea.png")


# Figure 18: Pearson correlation heatmap
corr_vars = {
    "Age": "age",
    "N Children": "num_children",
    "Hygiene Index": "hygiene_index",
}
corr_df = df[[v for v in corr_vars.values() if v in df.columns]].copy()
corr_df.columns = list(corr_vars.keys())[: len(corr_df.columns)]
rho = corr_df.corr(method="pearson")

annot = pd.DataFrame("", index=rho.index, columns=rho.columns)
for r in rho.index:
    for c in rho.columns:
        if r != c:
            r_val, p_val = stats.pearsonr(
                corr_df[r].dropna(),
                corr_df.loc[corr_df[r].notna() & corr_df[c].notna(), c],
            )
            annot.loc[r, c] = f"r={r_val:.3f}\np={p_val:.3f}"

fig, ax = plt.subplots(figsize=(6, 5))
sns.heatmap(
    rho,
    annot=annot.values,
    fmt="s",
    cmap="coolwarm",
    linewidths=0.5,
    vmin=-1,
    vmax=1,
    cbar_kws={"label": "Pearson r"},
    ax=ax,
)
ax.set_title(
    f"Pearson Correlations: Age, Household Size, Hygiene Index (N={n})", fontsize=10
)
plt.tight_layout()
save_fig(fig, "fig18_correlation_heatmap.png")


# Figure 19: Forest plot — logistic regression predictors of diarrhoea
# OR and 95% CI from blocked logistic regression (Table 13 in results)
predictors = [
    "Number of Children\n(per unit increase)",
    "Water Source\n(Tap Water vs. Tanker)",
    "Parent Education\n(Primary vs. No Education)",
    "Parent Education\n(Secondary vs. No Education)",
    "Toilet in Area\n(Yes vs. No)",
]
ors = [1.658, 0.088, 0.417, 0.290, 3.100]
ci_lower = [1.315, 0.043, 0.181, 0.117, 1.045]
ci_upper = [2.091, 0.180, 0.961, 0.722, 9.195]
p_vals = [0.000, 0.000, 0.040, 0.008, 0.041]

fig, ax = plt.subplots(figsize=(8, 4))
y_pos = np.arange(len(predictors))
ax.errorbar(
    ors,
    y_pos,
    xerr=[np.array(ors) - np.array(ci_lower), np.array(ci_upper) - np.array(ors)],
    fmt="o",
    color=BLUE,
    capsize=5,
    markersize=7,
)
for i, (or_val, p) in enumerate(zip(ors, p_vals)):
    ax.text(
        max(ci_upper[i], or_val) + 0.1,
        i,
        f"OR={or_val:.2f}, p={p:.3f}",
        va="center",
        fontsize=9,
    )
ax.axvline(1, color="red", linestyle="--", linewidth=1)
ax.set_yticks(y_pos)
ax.set_yticklabels(predictors, fontsize=9)
ax.set_xlabel("Odds Ratio (95% CI)")
ax.set_title(
    f"Predictors of Childhood Diarrhoea — Logistic Regression (N={n})\n"
    "Nagelkerke R²=0.680, Hosmer–Lemeshow p=0.333"
)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
plt.tight_layout()
save_fig(fig, "fig19_logistic_regression_forest_plot.png")

print(f"\nAll figures saved to: {FIGURES_DIR}")
