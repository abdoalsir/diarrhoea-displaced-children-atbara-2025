# Diarrhoeal Disease Among Displaced Children in Atbara City

## Alnhda Displacement Camp, Atbara, Nahr Al-Nil State, Sudan – 2025

**Study type:** Cross-sectional, community-based descriptive study

**Degree level:** MD (Clinical Medical Doctorate - Family Medicine)

**Institution:** Sudan Medical Specializations Board

**Sample size:** N = 345 displaced children (aged 7–12 years)

**Data analyst:** Abdulrahman Sirelkhatim

---

## Background

Diarrhoeal disease remains one of the leading causes of preventable childhood morbidity globally, with disproportionate
impact in humanitarian settings where water, sanitation, and hygiene (WASH) infrastructure has collapsed. Since the
outbreak of armed conflict in Sudan in April 2023, millions of civilians have been displaced into informal camps with
severely limited access to safe water, adequate sanitation, and basic healthcare.

Alnhda Camp in Atbara City, River Nile State, houses approximately 3,000 individuals across 687 families. The camp
consists primarily of tents and makeshift shelters with shared latrines, communal water points supplied by tankers,
and no formal waste management. These conditions are ideal for the transmission of waterborne illness, particularly
among children.

While global health surveillance overwhelmingly targets children under five, children aged 7–12 represent a critical
gap in diarrhoeal disease research. Their increased mobility, participation in household activities such as water
collection and food preparation, and attendance at overcrowded schools place them at significant risk — yet they are
rarely the focus of humanitarian health assessments. This study addresses that gap by providing prevalence estimates and
identifying the determinants of diarrhoeal disease in this neglected age group.

## Objectives

- Estimate the prevalence and frequency of diarrhoeal episodes among displaced children aged 7–12 in Alnhda Camp
- Describe treatment-seeking behavior and management practices
- Identify WASH, behavioral, and sociodemographic determinants of diarrhoeal disease
- Determine independent predictors of diarrhoea occurrence using multivariate analysis

## Study Design & Methods

| Component | Detail |
|-----------|--------|
| Design | Cross-sectional, community-based descriptive |
| Setting | Alnhda Displacement Camp, Atbara City, River Nile State |
| Population | Displaced children aged 7–12 years resident in camp ≥ 1 month |
| Sample size | N = 345 (all eligible participants aged 7–12 in the dataset) |
| Sampling | Simple random sampling |
| Data collection | Structured, interviewer-administered questionnaire (caregiver-reported) |

**Technical suite:**

| Tool | Purpose |
|------|---------|
| Python (pandas, numpy) | Age filtering, text-to-numeric recoding, Hygiene Index computation |
| IBM SPSS Statistics v26 | Full statistical analysis |
| Python (matplotlib, seaborn, scipy) | Figure generation |
| Jupyter Notebook | Exploratory data analysis |

**Statistical methods:**

- **Reliability:** Cronbach's Alpha for the 5-item Hygiene and Food Safety Scale
- **Descriptive:** Frequencies, percentages, means, SDs
- **Pearson correlation:** Continuous variables (age, household size, Hygiene Index)
- **Kendall's Tau-b:** Ordinal and binary variables (hygiene index vs. diarrhoea, displacement duration)
- **Kruskal-Wallis H:** Hygiene Index across nominal grouping variables (water source, toilet type, waste disposal,
parental education)
- **Independent samples t-tests:** Continuous variables by diarrhoea status
- **Chi-square with Phi coefficient:** Categorical determinants of diarrhoea
- **Multiple linear regression:** Predictors of Hygiene Index (Adjusted R² = 0.357)
- **Stepwise forward logistic regression:** Independent predictors of diarrhoea (Nagelkerke R² = 0.570)

## Dataset

| File | Description |
|------|-------------|
| `1_data/raw/raw_data.xlsx` | Raw questionnaire responses (full dataset including out-of-age-range entries) |
| `1_data/cleaned/cleaned_data.xlsx` | Cleaned and filtered dataset (N = 345, age 7–12), with numeric recoded variables, Hygiene Index, and category variables |

## Repository Structure

```text
diarrhoea-displaced-children-atbara-2025/
│
├── README.md
├── .gitignore
├── .ls-lint.yml
├── .markdownlint.yml
├── .markdownlintignore
│
├── 1_data/
│   ├── raw/                        ← excluded from version control (privacy)
│   └── cleaned/
│       └── cleaned_data.xlsx
│
├── 2_cleaning/
│   └── cleaning.py
│
├── 3_notebooks/
│   └── exploratory_analysis.ipynb
│
├── 4_analysis/
│   ├── full_analysis.sps
│   └── figures.py
│
├── 5_figures/
│   └── (19 figures)
│
└── 6_docs/
    └── results_chapter.docx
```

## Key Results

### Scale Reliability

The 5-item Hygiene and Food Safety Scale (handwashing before eating, handwashing after toilet, soap availability,
hot/fresh food consumption, food covered/stored safely) achieved Cronbach's α = **0.660**.

### Diarrhoea Prevalence

**70.7% of children (n = 244) experienced diarrhoea in the two weeks prior to data collection.**

| Episodes | n | % |
|----------|---|---|
| None | 101 | 29.3% |
| 1 episode | 129 | 37.4% |
| 2–3 episodes | 94 | 27.2% |
| > 3 episodes | 21 | 6.1% |

Treatment was sought for 63.2% of cases. The most common treatment was ORS (34.8%), followed by antibiotics (17.4%)
and traditional/herbal remedies (16.5%). Notably, **29.0% of children received no treatment at all**.

### Sociodemographic Profile

Mean age 9.14 ± 1.46 years. Female children comprised 56.2%. School attendance: 62.6%. Most families had been
displaced for over six months (87.5%), with a mean of 3.71 ± 1.88 children per household. Parental education was
low: 33.3% had no formal education and only 9.6% had higher education.

### WASH Conditions

- **58.6%** of households relied on tanker water as their primary source
- Only **18.8%** treated water before consumption
- **60.3%** used shared latrines; 4.9% practiced open defecation
- **75.9%** disposed of household waste by dumping in open areas
- **81.2%** had stagnant water or sewage near their household

### Hygiene Index

Mean Hygiene Index: **1.051 ± 0.354** (scale 0.40–1.80). 38.8% of children were classified as having poor hygiene,29.9%
moderate, and 31.3% good.

### Correlation Analysis

- Number of children per household negatively correlated with Hygiene Index (r = −0.356, p < 0.001): larger families had
significantly worse hygiene
- Hygiene Index negatively correlated with diarrhoea presence (τ = −0.359, p < 0.001)
- Age was not significantly correlated with hygiene or household size

### Kruskal-Wallis Findings (Hygiene Index)

| Variable | H | p |
|----------|---|---|
| Water source | 44.269 | < 0.001 |
| Toilet type | 24.089 | < 0.001 |
| Waste disposal | 30.442 | < 0.001 |
| Parental education | 11.136 | 0.011 |
| Food prepared by | 2.965 | 0.227 (ns) |

### Bivariate Determinants of Diarrhoea

| Risk Factor | Highest Risk Group | Prevalence | p |
|-------------|-------------------|-----------|---|
| Water source | Tanker water | 87.1% | < 0.001 |
| Toilet type | Open defecation | 94.1% | < 0.001 |
| Hygiene Index | Poor hygiene | 91.0% | < 0.001 |
| Waste disposal | Burned waste | 92.9% | < 0.001 |
| Stagnant water | Yes | 76.8% | < 0.001 |
| Parental education | No education | 82.6% | < 0.001 |

### Multivariate Analysis

**Linear Regression — Predictors of Hygiene Index** (Adjusted R² = 0.357):

| Predictor | B | p | Direction |
|-----------|---|---|-----------|
| Number of children | −0.077 | < 0.001 | More children → worse hygiene |
| Displacement duration | −0.117 | 0.015 | Longer → worse hygiene |
| Water source (better) | 0.049 | < 0.001 | Better water → better hygiene |
| Water treatment | 0.307 | < 0.001 | Treatment → better hygiene |
| Toilet type (better) | 0.114 | < 0.001 | Better sanitation → better hygiene |
| Waste disposal (poor) | −0.096 | 0.002 | Poor disposal → worse hygiene |
| Stagnant water | −0.097 | 0.031 | Presence → worse hygiene |
| Food prepared by | −0.101 | < 0.001 | Non-parental caregiver → worse hygiene |

**Stepwise Logistic Regression — Predictors of Diarrhoea** (Nagelkerke R² = 0.570, Hosmer–Lemeshow p = 0.318, accuracy
= 85.8%):

| Predictor | OR | p | Interpretation |
|-----------|-----|---|----------------|
| Number of children | 1.658 | < 0.001 | Larger family → ↑ risk |
| Tap water vs. tankers | 0.088 | < 0.001 | Safe water → strong protection |
| Flush toilet vs. pit latrine | 0.028 | 0.001 | Better sanitation → strong protection |
| Toilet within shelter area | 3.100 | 0.041 | Internal toilet → ↑ risk |
| Parent secondary education vs. none | 0.290 | 0.008 | Higher education → ↓ risk |
| Parent primary education vs. none | 0.417 | 0.040 | Higher education → ↓ risk |

Access to tap water was the single strongest protective factor (OR = 0.088), reducing the odds of diarrhoea by over 90%.

> **Note on two counterintuitive findings:** River/stream water appeared protective compared to tanker water
(OR = 0.09), but only 12 participants used this source, so the estimate is unreliable. Having a toilet in the area was
associated with *higher* diarrhoea odds (OR = 3.10), likely because shared communal latrines in displacement camps can
be a contamination source when poorly maintained. Both are kept in the model for completeness but shouldn't be
over-interpreted.

## Selected Figures

**Diarrhoea Prevalence by Hygiene Category**
![Hygiene](5_figures/fig14_diarrhoea_by_hygiene_index.png)

**Continuous Variables by Diarrhoea Status**
![Continuous](5_figures/fig17_continuous_vars_by_diarrhoea.png)

**Logistic Regression Forest Plot**
![Forest Plot](5_figures/fig19_logistic_regression_forest_plot.png)

## Limitations

- **Cross-sectional design:** Causal direction between risk factors and diarrhoea cannot be established.
- **Caregiver-reported data:** All outcomes (diarrhoea episodes, treatment) were reported by caregivers and subject to
recall bias.
- **Single camp setting:** Findings from Alnhda Camp may not generalize to all displacement camps in Sudan.
- **Hygiene scale brevity:** The 5-item scale (α = 0.660) captures a limited range of hygiene behaviors.
- **Exclusion of children under 7:** Results cannot be compared directly to the under-five literature.

## Files

| Script | Purpose |
|--------|---------|
| `2_cleaning/cleaning.py` | Filters to age 7–12, cleans erroneous gender entries, recodes all text variables to numeric, computes Hygiene Index and category |
| `3_notebooks/exploratory_analysis.ipynb` | EDA: data quality, demographics, WASH conditions, hygiene index distribution, key bivariate patterns |
| `4_analysis/figures.py` | All 19 figures generated from cleaned data |
| `4_analysis/full_analysis.sps` | SPSS syntax: reliability, descriptives, Pearson/Kendall correlations, Kruskal-Wallis, t-tests, chi-square, multiple linear regression, stepwise logistic regression |

---

**Data analyst:** *Abdulrahman Sirelkhatim | Analysis conducted October 2025*
