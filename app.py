import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="AQUAVILLAGE | Rural Water Analytics", page_icon="💧", layout="wide")
sns.set_theme(style="whitegrid")

REQUIRED = ["Village", "Water_Source", "Supply_Hours", "Distance_KM", "Shortage_Days", "Water_Quality_Score", "Monthly_Expense_INR"]

@st.cache_data
def sample_data():
    rng = np.random.default_rng(42)
    n = 250
    shortage = rng.integers(0, 26, n)
    distance = np.round(rng.uniform(0.1, 5.0, n), 2)
    quality = np.clip(95 - shortage * 0.8 + rng.normal(0, 10, n), 20, 100).round(1)
    expense = np.clip(100 + distance * 120 + shortage * 18 + rng.normal(0, 100, n), 50, 2500).round(0)
    df = pd.DataFrame({
        "Village": rng.choice(["Village A", "Village B", "Village C", "Village D", "Village E"], n),
        "Water_Source": rng.choice(["Borewell", "Open Well", "Public Tap", "River"], n),
        "Supply_Hours": rng.integers(1, 13, n),
        "Distance_KM": distance,
        "Shortage_Days": shortage,
        "Water_Quality_Score": quality,
        "Monthly_Expense_INR": expense
    })
    for col in ["Water_Quality_Score", "Distance_KM", "Monthly_Expense_INR"]:
        df.loc[rng.choice(df.index, 5, replace=False), col] = np.nan
    return pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

def clean_data(data):
    result = data.drop_duplicates().copy()
    for col in result.select_dtypes(include="number"):
        result[col] = result[col].fillna(result[col].median())
    for col in result.select_dtypes(exclude="number"):
        if result[col].isna().any():
            result[col] = result[col].fillna(result[col].mode().iloc[0])
    return result

st.sidebar.title("💧 AQUAVILLAGE")
st.sidebar.caption("Rural Drinking Water Analytics")
page = st.sidebar.radio("Navigate", ["Dashboard Overview", "Dataset & EDA", "Data Cleaning", "Two Main Plots", "Outlier Analysis", "Village-wise Insights"])
uploaded = st.sidebar.file_uploader("Optional: upload household survey CSV", type=["csv"])
if uploaded:
    raw = pd.read_csv(uploaded)
    missing = [c for c in REQUIRED if c not in raw.columns]
    if missing:
        st.error("CSV is missing required columns: " + ", ".join(missing))
        st.stop()
    source_note = "Uploaded household survey CSV"
else:
    raw = sample_data()
    source_note = "Simulated sample dataset"

df = clean_data(raw)
st.title("💧 AQUAVILLAGE")
st.subheader("Rural Drinking Water Availability and Quality Analysis")
st.caption("DAV Mini Project | Python • Pandas • NumPy • Matplotlib • Seaborn • Streamlit")
st.info(f"Data source: {source_note}. The built-in sample is simulated, not actual village survey evidence.")

if page == "Dashboard Overview":
    st.header("Project Overview")
    a, b, c, d = st.columns(4)
    a.metric("Household Records", f"{len(df):,}")
    b.metric("Average Supply", f"{df.Supply_Hours.mean():.1f} hours/day")
    c.metric("Average Quality Score", f"{df.Water_Quality_Score.mean():.1f}/100")
    d.metric("Average Monthly Expense", f"₹{df.Monthly_Expense_INR.mean():,.0f}")
    st.markdown("### Problem statement")
    st.write("Rural households may face irregular drinking-water supply, access difficulties, water-quality concerns and household water expenses. AQUAVILLAGE analyzes household water data to identify village-level shortages and explore how water-quality scores compare with household expenses.")
    st.markdown("### Project objectives")
    st.markdown("- Analyze rural household water availability and access.\n- Compare average shortage days across villages.\n- Explore water-quality scores and monthly household expenses.\n- Clean and summarize the dataset for understandable insights.")
    st.caption("The overview metrics are calculated from the selected dataset. The two project visualizations are available under 'Two Main Plots'.")

elif page == "Dataset & EDA":
    st.header("Dataset and Exploratory Data Analysis")
    st.subheader("Raw dataset preview")
    st.dataframe(raw.head(25), use_container_width=True)
    x, y, z = st.columns(3)
    x.metric("Rows", len(raw))
    y.metric("Columns", len(raw.columns))
    z.metric("Duplicate rows", int(raw.duplicated().sum()))
    left, right = st.columns(2)
    with left:
        st.subheader("Missing values")
        st.dataframe(raw.isna().sum().rename("Missing Count"))
    with right:
        st.subheader("Data types")
        st.dataframe(raw.dtypes.astype(str).rename("Data Type"))
    st.subheader("Descriptive statistics")
    st.dataframe(df.describe().T, use_container_width=True)
    st.download_button("Download cleaned dataset", df.to_csv(index=False).encode("utf-8"), "aquavillage_cleaned_data.csv", "text/csv")

elif page == "Data Cleaning":
    st.header("Data Preprocessing")
    st.markdown("1. Remove duplicate records.\n2. Fill missing numerical values using the median.\n3. Fill missing categorical values using the mode.\n4. Demonstrate one-hot encoding for categorical data.")
    st.dataframe(pd.DataFrame({"Missing Before Cleaning": raw.isna().sum(), "Missing After Cleaning": df.isna().sum()}), use_container_width=True)
    x, y = st.columns(2)
    x.metric("Rows before cleaning", len(raw))
    y.metric("Rows after duplicate removal", len(df))
    cat = st.selectbox("Choose a categorical column for one-hot encoding", df.select_dtypes(exclude="number").columns.tolist())
    st.dataframe(pd.get_dummies(df[[cat]], dtype=int).head(15), use_container_width=True)

elif page == "Two Main Plots":
    st.header("Two Main Visualizations")
    st.subheader("1. Bar Chart – Average water shortage days by village")
    shortage = df.groupby("Village")["Shortage_Days"].mean().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(9, 4))
    shortage.plot(kind="bar", ax=ax)
    ax.set_title("Average Water Shortage Days by Village")
    ax.set_xlabel("Village")
    ax.set_ylabel("Average shortage days")
    ax.tick_params(axis="x", rotation=0)
    st.pyplot(fig)
    plt.close(fig)
    st.write("Interpretation: A taller bar indicates a higher average number of water-shortage days in that village.")
    st.divider()
    st.subheader("2. Scatter Plot – Water quality score vs monthly household expense")
    fig, ax = plt.subplots(figsize=(9, 4))
    sns.scatterplot(data=df, x="Water_Quality_Score", y="Monthly_Expense_INR", hue="Village", ax=ax)
    ax.set_title("Water Quality Score vs Monthly Household Expense")
    ax.set_xlabel("Water quality score (illustrative)")
    ax.set_ylabel("Monthly household expense (₹)")
    st.pyplot(fig)
    plt.close(fig)
    st.write("Interpretation: Each point represents a household. The plot explores how quality scores and expenses vary together; correlation does not prove causation.")

elif page == "Outlier Analysis":
    st.header("Outlier Detection Using IQR")
    col = st.selectbox("Select a numerical variable", ["Monthly_Expense_INR", "Distance_KM", "Water_Quality_Score", "Supply_Hours"])
    q1, q3 = df[col].quantile([0.25, 0.75])
    iqr = q3 - q1
    low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    outliers = df[(df[col] < low) | (df[col] > high)]
    a, b, c = st.columns(3)
    a.metric("Q1", f"{q1:.2f}")
    b.metric("Q3", f"{q3:.2f}")
    c.metric("IQR", f"{iqr:.2f}")
    st.write(f"Lower bound: **{low:.2f}** | Upper bound: **{high:.2f}**")
    st.metric("Detected outliers", len(outliers))
    fig, ax = plt.subplots(figsize=(8, 4))
    sns.boxplot(y=df[col], ax=ax)
    ax.set_title(f"IQR Outlier Analysis: {col}")
    st.pyplot(fig)
    plt.close(fig)
    st.dataframe(outliers, use_container_width=True)

elif page == "Village-wise Insights":
    st.header("Village-wise Analysis")
    summary = df.groupby("Village").agg(
        Average_Supply_Hours=("Supply_Hours", "mean"),
        Average_Shortage_Days=("Shortage_Days", "mean"),
        Average_Water_Quality=("Water_Quality_Score", "mean"),
        Average_Monthly_Expense=("Monthly_Expense_INR", "mean")
    ).round(2)
    st.dataframe(summary, use_container_width=True)
    st.subheader("Key observations in the current dataset")
    st.write(f"Highest average shortage: **{summary.Average_Shortage_Days.idxmax()}**")
    st.write(f"Lowest average quality score: **{summary.Average_Water_Quality.idxmin()}**")
    st.write(f"Highest average monthly expense: **{summary.Average_Monthly_Expense.idxmax()}**")
    st.caption("These observations describe the selected dataset only; verify with real survey and certified laboratory data before making real-world claims.")
    st.download_button("Download village-wise summary", summary.to_csv().encode("utf-8"), "village_wise_summary.csv", "text/csv")
