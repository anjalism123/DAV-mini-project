# AQUAVILLAGE – Rural Drinking Water Analytics

## Problem statement
Rural households may experience irregular drinking-water supply, difficulty accessing water sources, water-quality concerns and household water expenses. AQUAVILLAGE uses Python-based Data Analytics and Visualization to organize household water information, compare village-level shortages and explore how water-quality scores compare with household expenses.

## Main visualizations
1. Bar chart: Average water shortage days by village.
2. Scatter plot: Water quality score vs monthly household water expense.

## Techniques used
- NumPy and Pandas for data generation and handling
- Exploratory Data Analysis and descriptive statistics
- Missing-value and duplicate analysis
- Median imputation for numerical columns and mode imputation for categorical columns
- One-hot encoding
- IQR-based outlier detection
- Village-wise grouping and summary

## Live dashboard

Open the deployed AQUAVILLAGE dashboard: https://dav-mini-project-hk96bub2cl9izgsffgpxji.streamlit.app/

## Run locally
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Open https://share.streamlit.io/ and sign in with GitHub.
2. Choose Create app.
3. Select this repository, branch `main`, and main file path `app.py`.
4. Click Deploy.

## Dataset limitation
The built-in dataset contains 250 simulated household records for demonstration. It is not collected from real villages. Water-quality scores are illustrative indicators, not laboratory measurements or official water-safety classifications. Upload a verified household survey CSV to analyze real data. Required columns:

`Village, Water_Source, Supply_Hours, Distance_KM, Shortage_Days, Water_Quality_Score, Monthly_Expense_INR`
