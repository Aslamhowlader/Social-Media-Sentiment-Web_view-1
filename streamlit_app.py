
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page Configuration
st.set_page_config(
    page_title="Social Media Virality Prediction",
    page_icon="📊",
    layout="wide"
)

sns.set_theme(style="whitegrid")

# Title
st.title("📊 Social Media Virality Prediction Dashboard")
st.write("Analyze virality predictions, class probabilities and trend scores.")

# Sample Prediction Data
df = pd.DataFrame({
    "platform": ["TikTok", "X", "YouTube", "Instagram", "Reddit"],
    "topic": ["Technology", "Gaming", "Sports", "Entertainment", "Health"],
    "likes": [410000, 800, 700000, 600, 12000],
    "virality_prediction": ["Medium", "Low", "High", "Low", "Low"],
    "P(Low)": [0.048, 0.977, 0.029, 0.968, 0.855],
    "P(Medium)": [0.608, 0.022, 0.471, 0.030, 0.142],
    "P(High)": [0.344, 0.001, 0.501, 0.002, 0.003],
    "trend_score_prediction": [31.705, 1.714, 41.619, 3.649, 4.907]
})

# Sidebar
st.sidebar.header("Dashboard Filters")

platforms = st.sidebar.multiselect(
    "Select Platform",
    options=df["platform"].unique(),
    default=df["platform"].unique()
)

filtered_df = df[df["platform"].isin(platforms)]

# KPI Metrics
st.subheader("Prediction Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Posts", len(filtered_df))
col2.metric("Low", (filtered_df["virality_prediction"] == "Low").sum())
col3.metric("Medium", (filtered_df["virality_prediction"] == "Medium").sum())
col4.metric("High", (filtered_df["virality_prediction"] == "High").sum())

st.divider()

# Prediction Table
st.subheader("📋 Virality Prediction Results")
st.dataframe(filtered_df, use_container_width=True)

# Charts
st.subheader("📈 Data Visualizations")

col1, col2 = st.columns(2)

with col1:
    st.markdown("**1. Virality Distribution**")
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.countplot(
        data=filtered_df,
        x="virality_prediction",
        order=["Low", "Medium", "High"],
        ax=ax
    )
    ax.set_xlabel("Virality Level")
    ax.set_ylabel("Number of Posts")
    st.pyplot(fig)
    plt.close(fig)

with col2:
    st.markdown("**2. Class Probability Comparison**")
    fig, ax = plt.subplots(figsize=(7, 4))
    filtered_df.set_index("platform")[
        ["P(Low)", "P(Medium)", "P(High)"]
    ].plot(kind="bar", ax=ax)
    ax.set_ylabel("Probability")
    ax.set_ylim(0, 1.1)
    ax.tick_params(axis="x", rotation=15)
    st.pyplot(fig)
    plt.close(fig)

col3, col4 = st.columns(2)

with col3:
    st.markdown("**3. Trend Score Comparison**")
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.barplot(
        data=filtered_df,
        x="platform",
        y="trend_score_prediction",
        ax=ax
    )
    ax.set_ylabel("Trend Score")
    ax.tick_params(axis="x", rotation=15)
    st.pyplot(fig)
    plt.close(fig)

with col4:
    st.markdown("**4. Likes vs Trend Score**")
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.scatterplot(
        data=filtered_df,
        x="likes",
        y="trend_score_prediction",
        hue="virality_prediction",
        s=120,
        ax=ax
    )
    ax.set_xlabel("Likes")
    ax.set_ylabel("Trend Score")
    st.pyplot(fig)
    plt.close(fig)

# Heatmap
st.subheader("🔥 Prediction Probability Heatmap")

fig, ax = plt.subplots(figsize=(9, 4))

sns.heatmap(
    filtered_df.set_index("platform")[
        ["P(Low)", "P(Medium)", "P(High)"]
    ],
    annot=True,
    fmt=".3f",
    cmap="YlGnBu",
    vmin=0,
    vmax=1,
    ax=ax
)

st.pyplot(fig)
plt.close(fig)

# Download CSV
st.subheader("⬇️ Download Results")

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Prediction CSV",
    data=csv,
    file_name="virality_predictions.csv",
    mime="text/csv"
)

st.success("Dashboard loaded successfully!")
