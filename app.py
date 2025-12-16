import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

# -------------------------
# STREAMLIT CONFIG
# -------------------------
st.set_page_config(
    page_title="Breast Cancer Dashboard",
    layout="wide",
    page_icon="📊",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
    }
    .header-title {
        color: #1f77b4;
        font-size: 2.5em;
        font-weight: bold;
        margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="header-title">📊 Breast Cancer Analysis Dashboard</div>', unsafe_allow_html=True)
st.markdown("#### Interactive exploration of demographics, tumor characteristics & survival patterns")
st.write("---")

# -------------------------
# LOAD & PREPROCESS DATA
# -------------------------
df = pd.read_csv("data.csv")

# ---- PREPROCESSING -----

# 1. Remove duplicate rows
df.drop_duplicates(inplace=True)

# 2. Handle missing numeric values with median
num_cols = df.select_dtypes(include=['float64', 'int64']).columns
df[num_cols] = df[num_cols].fillna(df[num_cols].median())

# 3. Handle missing categorical values with mode
cat_cols = df.select_dtypes(include=['object']).columns
df[cat_cols] = df[cat_cols].fillna(df[cat_cols].mode().iloc[0])

# 4. Clean column names (remove spaces)
df.columns = df.columns.str.strip().str.replace(" ", "_")

# 5. Create new feature: Tumor Size Category
df["Tumor_Size_Category"] = pd.cut(
    df["Tumor_Size"],
    bins=[0, 20, 50, 200],
    labels=["Small", "Medium", "Large"]
)

# 6. Remove impossible values (Age cannot be zero or negative)
df = df[df["Age"] > 0]

st.sidebar.success("Preprocessing Completed ✔")

# -------------------------
# SIDEBAR FILTERS & STATS
# -------------------------
st.sidebar.header("🔍 Filters & Controls")

race_filter = st.sidebar.multiselect(
    "Filter by Race",
    options=df["Race"].unique(),
    default=df["Race"].unique()
)

status_filter = st.sidebar.multiselect(
    "Filter by Status",
    options=df["Status"].unique(),
    default=df["Status"].unique()
)

age_range = st.sidebar.slider(
    "Age Range",
    min_value=int(df["Age"].min()),
    max_value=int(df["Age"].max()),
    value=(int(df["Age"].min()), int(df["Age"].max()))
)

filtered_df = df[
    (df["Race"].isin(race_filter)) &
    (df["Status"].isin(status_filter)) &
    (df["Age"] >= age_range[0]) &
    (df["Age"] <= age_range[1])
]

# Display key metrics
st.sidebar.markdown("---")
st.sidebar.subheader("📈 Quick Stats")
col_s1, col_s2 = st.sidebar.columns(2)
col_s1.metric("Total Patients", len(filtered_df))
col_s2.metric("Avg Age", f"{filtered_df['Age'].mean():.1f}")

# -------------------------
# KEY METRICS SECTION
# -------------------------
st.subheader("📊 Key Metrics")
metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)

with metric_col1:
    st.metric("Total Patients", len(filtered_df), delta=f"{len(filtered_df)/len(df)*100:.1f}% of total")

with metric_col2:
    avg_survival = filtered_df["Survival_Months"].mean()
    st.metric("Avg Survival (months)", f"{avg_survival:.1f}")

with metric_col3:
    survival_rate = (filtered_df["Status"] == "Alive").sum() / len(filtered_df) * 100 if len(filtered_df) > 0 else 0
    st.metric("Survival Rate", f"{survival_rate:.1f}%")

with metric_col4:
    avg_tumor = filtered_df["Tumor_Size"].mean()
    st.metric("Avg Tumor Size", f"{avg_tumor:.1f}")

st.write("---")

# -------------------------
# TOP DATA PREVIEW
# -------------------------
with st.expander("📄 View Filtered Data"):
    st.dataframe(filtered_df, use_container_width=True)

st.write("---")


# ============================================================
# SECTION 1 — AGE DISTRIBUTION
# ============================================================
col1, col2 = st.columns(2)

with col1:
    st.subheader("🟦 Age Distribution")

    fig_age, ax = plt.subplots(figsize=(6, 4))
    sns.histplot(filtered_df["Age"], kde=True, bins=20, ax=ax, color="#4A103E")
    ax.set_title("Age Distribution", fontsize=13)
    st.pyplot(fig_age)


# ============================================================
# SECTION 2 — PLOTLY SCATTER
# ============================================================
with col2:
    st.subheader("🟩 Tumor Size vs Age (Interactive)")

    fig_scatter = px.scatter(
        filtered_df,
        x="Age",
        y="Tumor_Size",
        color="Status",
        size="Tumor_Size",
        hover_data=["Race", "Grade", "Marital_Status", "Tumor_Size_Category"],
        title="Tumor Size vs Age",
    )

    st.plotly_chart(fig_scatter, use_container_width=True)

st.write("---")


# ============================================================
# SECTION 3 — VIOLIN PLOT
# ============================================================
col3, col4 = st.columns(2)

with col3:
    st.subheader("🟧 Tumor Size Distribution by Race")

    fig_violin, ax = plt.subplots(figsize=(6, 4))
    sns.violinplot(
        data=filtered_df,
        x="Race",
        y="Tumor_Size",
        palette="Set2",
        ax=ax
    )
    ax.set_title("Tumor Size Distribution by Race", fontsize=13)
    st.pyplot(fig_violin)


# ============================================================
# SECTION 4 — SURVIVAL MONTHS BOX PLOT
# ============================================================
with col4:
    st.subheader("🟥 Survival Months Comparison")

    fig_box = px.box(
        filtered_df,
        x="Status",
        y="Survival_Months",
        color="Status",
        title="Survival Months by Status"
    )

    st.plotly_chart(fig_box, use_container_width=True)

st.write("---")


# ============================================================
# SECTION 5 — PIE CHART (MARITAL STATUS DISTRIBUTION)
# ============================================================
st.subheader("🔵 Marital Status Distribution")

marital_counts = filtered_df["Marital_Status"].value_counts()

col_pie, _ = st.columns([1, 1])

with col_pie:
    fig_pie, ax = plt.subplots(figsize=(5, 5))
    ax.pie(
        marital_counts.values,
        labels=marital_counts.index,
        autopct='%1.1f%%',
        startangle=90
    )
    ax.axis('equal')
    st.pyplot(fig_pie)

st.success("✔ Dashboard Loaded Successfully!")
