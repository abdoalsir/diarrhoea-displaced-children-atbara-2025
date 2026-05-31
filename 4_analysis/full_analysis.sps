* Project  : Diarrhoeal Disease Among Displaced Children in Displaced Camps
*            in Atbara City, Sudan - 2025
* Script   : Full Statistical Analysis
* Author   : Abdulrahman Sirelkhatim
* Date     : October 2025
*
* NOTE: Update the FILE path in the GET DATA command below before running.
* Encoding: UTF-8.

GET DATA
  /TYPE=XLSX
  /FILE='C:\path\to\1_data\cleaned\cleaned_data.xlsx'
  /SHEET=name 'Sheet1'
  /READNAMES=ON.
CACHE.
EXECUTE.

VARIABLE LABELS
  age 'Age of Child (years)'
  num_children 'Number of Children per Household'
  Gender 'Child Gender'
  School_Attend 'School Attendance'
  Duration_Displace 'Duration of Displacement'
  Parent_Education 'Parental Education Level'
  DV_Diarrhea_Binary 'Diarrhoea in Past 2 Weeks (1=Yes, 0=No)'
  Episodes_2Wk 'Number of Diarrhoeal Episodes in Past 2 Weeks'
  Treatment_Rec 'Treatment Received (1=Yes, 0=No)'
  Water_Source 'Primary Drinking Water Source'
  Water_Treated 'Water Treated Before Consumption'
  Toilet_Type 'Type of Toilet Facility'
  Toilet_InArea 'Toilet Located Within Shelter Area'
  Waste_Disposal 'Household Waste Disposal Method'
  Stagnant_Water 'Stagnant Water or Sewage Near Household'
  HW_Before_Eat 'Handwashing Before Eating'
  HW_After_Toilet 'Handwashing After Using Toilet'
  Soap_Available 'Soap Available for Handwashing'
  Food_Prepared_By 'Who Prepares the Child''s Food'
  Food_Hot_Fresh 'Food Eaten Hot and Freshly Prepared'
  Food_Covered 'Food Covered or Stored Safely'
  hygiene_index 'Composite Hygiene and Food Safety Index (4 items)'
  hygiene_category 'Hygiene Index Category (Poor/Moderate/Good)'
  hygiene_category_num 'Hygiene Index Category (Numeric)'
  gender_num 'Gender (Numeric: 1=Male, 2=Female)'
  school_num 'School Attendance (Numeric: 0=No, 1=Yes)'
  displacement_num 'Duration of Displacement (Numeric)'
  parent_edu_num 'Parental Education (Numeric)'
  water_source_num 'Water Source (Numeric)'
  water_treated_num 'Water Treated (Numeric: 0=No, 1=Yes)'
  toilet_type_num 'Toilet Type (Numeric)'
  toilet_inarea_num 'Toilet in Area (Numeric: 0=No, 1=Yes)'
  waste_disposal_num 'Waste Disposal (Numeric)'
  stagnant_water_num 'Stagnant Water (Numeric: 0=No, 1=Yes)'
  hw_before_eat_num 'Handwashing Before Eating (Numeric)'
  hw_after_toilet_num 'Handwashing After Toilet (Numeric)'
  soap_available_num 'Soap Available (Numeric)'
  food_hot_fresh_num 'Food Hot/Fresh (Numeric)'.

VALUE LABELS
  gender_num 1 'Male' 2 'Female'
  /school_num 0 'Not Attending' 1 'Attending'
  /displacement_num 1 '< 3 Months' 2 '3-6 Months' 3 '> 6 Months'
  /parent_edu_num 1 'No Education' 2 'Primary' 3 'Secondary' 4 'Higher Education'
  /DV_Diarrhea_Binary 0 'No Diarrhoea' 1 'Diarrhoea'
  /treatment_rec_num 0 'No' 1 'Yes'
  /water_source_num 1 'Tankers' 2 'Well' 3 'River/Stream' 4 'Tap Water' 5 'Other'
  /water_treated_num 0 'No' 1 'Yes'
  /toilet_type_num 1 'Open Defecation' 2 'Pit Latrine' 3 'Shared Latrine' 4 'Flush Toilet'
  /toilet_inarea_num 0 'External' 1 'Within Shelter Area'
  /waste_disposal_num 1 'Dumped in Open' 2 'Burned' 3 'Buried' 4 'Collected by Services'
  /stagnant_water_num 0 'No' 1 'Yes'
  /hygiene_category_num 1 'Poor' 2 'Moderate' 3 'Good'
  /hw_before_eat_num hw_after_toilet_num 1 'Never' 2 'Sometimes' 3 'Always'
  /soap_available_num food_hot_fresh_num 1 'No' 2 'Yes'.
EXECUTE.

* Reliability: 4-item Hygiene and Food Safety Scale.
RELIABILITY
  /VARIABLES=hw_before_eat_num hw_after_toilet_num soap_available_num food_hot_fresh_num
  /SCALE('Hygiene and Food Safety Scale') ALL
  /MODEL=ALPHA
  /STATISTICS=DESCRIPTIVE SCALE CORR
  /SUMMARY=TOTAL.

* Descriptive statistics: continuous variables.
DESCRIPTIVES VARIABLES=age num_children hygiene_index
  /STATISTICS=MEAN STDDEV MIN MAX.

* Descriptive statistics: categorical variables.
FREQUENCIES VARIABLES=gender_num school_num displacement_num parent_edu_num
  DV_Diarrhea_Binary Episodes_2Wk treatment_rec_num
  Q10_ORS Q10_Antibiotics Q10_Traditional Q10_None Q10_Other
  water_source_num water_treated_num toilet_type_num toilet_inarea_num
  waste_disposal_num stagnant_water_num hygiene_category_num
  hw_before_eat_num hw_after_toilet_num soap_available_num food_hot_fresh_num
  /STATISTICS=MODE /BARCHART PERCENT.

* Pearson correlations: continuous variables.
CORRELATIONS
  /VARIABLES=age num_children hygiene_index
  /PRINT=TWOTAIL NOSIG.

* Kendall's Tau-b: ordinal and binary variables.
NONPAR CORR
  /VARIABLES=hygiene_index DV_Diarrhea_Binary displacement_num Episodes_2Wk parent_edu_num
  /PRINT=KENDALL TWOTAIL NOSIG.

* Kruskal-Wallis H: hygiene index across nominal grouping variables.
NPAR TESTS
  /K-W=hygiene_index BY water_source_num(1 5).
NPAR TESTS
  /K-W=hygiene_index BY toilet_type_num(1 4).
NPAR TESTS
  /K-W=hygiene_index BY waste_disposal_num(1 4).
NPAR TESTS
  /K-W=hygiene_index BY food_prepared_num(1 3).
NPAR TESTS
  /K-W=hygiene_index BY parent_edu_num(1 4).

* Independent samples t-tests: continuous variables by diarrhoea status.
T-TEST GROUPS=DV_Diarrhea_Binary(0 1)
  /VARIABLES=age num_children hygiene_index
  /MISSING=ANALYSIS /CRITERIA=CI(.95).

* Chi-square tests: categorical determinants of diarrhoea.
CROSSTABS /TABLES=gender_num BY DV_Diarrhea_Binary /CELLS=COUNT ROW /STATISTICS=CHISQ PHI.
CROSSTABS /TABLES=school_num BY DV_Diarrhea_Binary /CELLS=COUNT ROW /STATISTICS=CHISQ PHI.
CROSSTABS /TABLES=displacement_num BY DV_Diarrhea_Binary /CELLS=COUNT ROW /STATISTICS=CHISQ PHI.
CROSSTABS /TABLES=parent_edu_num BY DV_Diarrhea_Binary /CELLS=COUNT ROW /STATISTICS=CHISQ PHI.
CROSSTABS /TABLES=water_source_num BY DV_Diarrhea_Binary /CELLS=COUNT ROW /STATISTICS=CHISQ PHI.
CROSSTABS /TABLES=water_treated_num BY DV_Diarrhea_Binary /CELLS=COUNT ROW /STATISTICS=CHISQ PHI.
CROSSTABS /TABLES=toilet_type_num BY DV_Diarrhea_Binary /CELLS=COUNT ROW /STATISTICS=CHISQ PHI.
CROSSTABS /TABLES=toilet_inarea_num BY DV_Diarrhea_Binary /CELLS=COUNT ROW /STATISTICS=CHISQ PHI.
CROSSTABS /TABLES=waste_disposal_num BY DV_Diarrhea_Binary /CELLS=COUNT ROW /STATISTICS=CHISQ PHI.
CROSSTABS /TABLES=stagnant_water_num BY DV_Diarrhea_Binary /CELLS=COUNT ROW /STATISTICS=CHISQ PHI.
CROSSTABS /TABLES=hygiene_category_num BY DV_Diarrhea_Binary /CELLS=COUNT ROW /STATISTICS=CHISQ PHI.
CROSSTABS /TABLES=food_prepared_num BY DV_Diarrhea_Binary /CELLS=COUNT ROW /STATISTICS=CHISQ PHI.

* Multiple linear regression: predictors of Hygiene Index.
REGRESSION
  /MISSING LISTWISE
  /STATISTICS COEFF OUTS R ANOVA COLLIN TOL
  /CRITERIA=PIN(.05) POUT(.10)
  /DEPENDENT hygiene_index
  /METHOD=ENTER gender_num age parent_edu_num displacement_num num_children
    water_source_num water_treated_num toilet_type_num waste_disposal_num
    stagnant_water_num food_prepared_num school_num.

* Blocked logistic regression: predictors of diarrhoea.
LOGISTIC REGRESSION VAR=DV_Diarrhea_Binary
  /METHOD=ENTER gender_num age school_num parent_edu_num num_children
  /METHOD=ENTER water_source_num water_treated_num toilet_type_num toilet_inarea_num
    waste_disposal_num stagnant_water_num
  /METHOD=ENTER hygiene_index
  /PRINT=GOODFIT CI(95) ITER(1)
  /CRITERIA=PIN(0.05) POUT(0.10) ITERATE(20) CUT(0.5).

* Stepwise forward logistic regression: refined predictors of diarrhoea.
LOGISTIC REGRESSION VAR=DV_Diarrhea_Binary
  /METHOD=FSTEP(WALD) gender_num age school_num parent_edu_num num_children
    water_source_num water_treated_num toilet_type_num toilet_inarea_num
    waste_disposal_num stagnant_water_num hygiene_index
  /PRINT=GOODFIT CI(95)
  /CRITERIA=PIN(0.05) POUT(0.10) ITERATE(20) CUT(0.5).

* NOTE: Update the OUTFILE path below before saving.
SAVE OUTFILE='C:\path\to\1_data\cleaned\cleaned_data.sav' /COMPRESSED.
EXECUTE.
