# ============================================================
# CodeAlpha Data Analytics Internship - Task 2
# Netflix Data Visualization Dashboard
# Developed by: Lisika Karunakaran
# ============================================================

import streamlit as st
import pandas as pd
import plotly.express as px

# ------------------------------------------------------------
# Page Configuration
# ------------------------------------------------------------

st.set_page_config(
    page_title="Netflix Data Visualization Dashboard",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------------------------------------------
# Custom CSS
# ------------------------------------------------------------

st.markdown("""
<style>

.main{
    background-color:#0E1117;
}

h1{
    color:#E50914;
    text-align:center;
    font-weight:bold;
}

h2,h3{
    color:white;
}

.metric-container{
    background-color:#1E1E1E;
    padding:15px;
    border-radius:10px;
    border:1px solid #333333;
}

.sidebar .sidebar-content{
    background-color:#161A1D;
}

</style>
""", unsafe_allow_html=True)

# ------------------------------------------------------------
# Load Dataset
# ------------------------------------------------------------

@st.cache_data
def load_data():

    df = pd.read_csv("dataset/netflix_titles.csv")

    # Remove duplicates
    df = df.drop_duplicates()

    # Handle missing values
    df["director"] = df["director"].fillna("Unknown")
    df["cast"] = df["cast"].fillna("Not Available")
    df["country"] = df["country"].fillna("Unknown")
    df["rating"] = df["rating"].fillna("Not Rated")
    df["duration"] = df["duration"].fillna("Unknown")

    df["date_added"] = pd.to_datetime(
        df["date_added"],
        errors="coerce"
    )

    return df


df = load_data()

# ------------------------------------------------------------
# Header
# ------------------------------------------------------------

st.title("🎬 Netflix Data Visualization Dashboard")

st.markdown("""
### CodeAlpha Data Analytics Internship - Task 2

**Developed by:** **Lisika Karunakaran**

This dashboard provides interactive visualizations and insights from the Netflix Movies & TV Shows dataset.
""")

st.markdown("---")

# ------------------------------------------------------------
# Sidebar
# ------------------------------------------------------------

st.sidebar.title("Dashboard Filters")

# Content Type Filter
content_type = st.sidebar.multiselect(
    "Content Type",
    options=sorted(df["type"].dropna().unique()),
    default=sorted(df["type"].dropna().unique())
)

# Country Filter
country = st.sidebar.multiselect(
    "Country",
    options=sorted(df["country"].dropna().unique()),
    default=sorted(df["country"].dropna().unique())
)

# Rating Filter
rating = st.sidebar.multiselect(
    "Rating",
    options=sorted(df["rating"].dropna().unique()),
    default=sorted(df["rating"].dropna().unique())
)

# Release Year Filter
years = sorted(df["release_year"].unique())

selected_year = st.sidebar.slider(
    "Release Year",
    min_value=int(min(years)),
    max_value=int(max(years)),
    value=(int(min(years)), int(max(years)))
)

# ------------------------------------------------------------
# Apply Filters
# ------------------------------------------------------------

filtered_df = df[
    (df["type"].isin(content_type)) &
    (df["country"].isin(country)) &
    (df["rating"].isin(rating)) &
    (df["release_year"].between(selected_year[0], selected_year[1]))
]

st.success(f"Showing **{len(filtered_df)}** titles based on the selected filters.")
# ============================================================
# KPI DASHBOARD
# ============================================================

st.markdown("## 📊 Dashboard Overview")

# -----------------------------
# Calculate KPIs
# -----------------------------

total_titles = len(filtered_df)

total_movies = filtered_df[filtered_df["type"] == "Movie"].shape[0]

total_tvshows = filtered_df[filtered_df["type"] == "TV Show"].shape[0]

total_countries = filtered_df["country"].nunique()

total_directors = filtered_df["director"].nunique()

total_genres = (
    filtered_df["listed_in"]
    .str.split(", ")
    .explode()
    .nunique()
)

average_release_year = int(filtered_df["release_year"].mean())

# -----------------------------
# First Row KPI Cards
# -----------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="🎬 Total Titles",
        value=f"{total_titles:,}"
    )

with col2:
    st.metric(
        label="🎥 Movies",
        value=f"{total_movies:,}"
    )

with col3:
    st.metric(
        label="📺 TV Shows",
        value=f"{total_tvshows:,}"
    )

with col4:
    st.metric(
        label="🌍 Countries",
        value=f"{total_countries:,}"
    )

# -----------------------------
# Second Row KPI Cards
# -----------------------------

col5, col6, col7 = st.columns(3)

with col5:
    st.metric(
        label="🎭 Directors",
        value=f"{total_directors:,}"
    )

with col6:
    st.metric(
        label="🎯 Genres",
        value=f"{total_genres:,}"
    )

with col7:
    st.metric(
        label="📅 Avg Release Year",
        value=average_release_year
    )

st.markdown("---")

# ============================================================
# QUICK DATASET SUMMARY
# ============================================================

st.subheader("📋 Dataset Summary")

summary1, summary2 = st.columns(2)

with summary1:

    st.info(f"""
**Dataset Name**

Netflix Movies & TV Shows

**Records Available**

{total_titles:,}

**Movies**

{total_movies:,}

**TV Shows**

{total_tvshows:,}
""")

with summary2:

    st.info(f"""
**Countries**

{total_countries}

**Directors**

{total_directors}

**Genres**

{total_genres}

**Average Release Year**

{average_release_year}
""")

st.markdown("---")
# ============================================================
# VISUALIZATIONS
# ============================================================

st.header("📈 Netflix Data Visualizations")

# -----------------------------
# Row 1
# -----------------------------

col1, col2 = st.columns(2)

# Movies vs TV Shows
with col1:

    type_data = (
        filtered_df["type"]
        .value_counts()
        .reset_index()
    )

    type_data.columns = ["Type", "Count"]

    fig = px.pie(
        type_data,
        names="Type",
        values="Count",
        hole=0.45,
        color_discrete_sequence=px.colors.sequential.Reds_r,
        title="Movies vs TV Shows"
    )

    st.plotly_chart(fig, use_container_width=True)


# Ratings Distribution
with col2:

    rating_data = (
        filtered_df["rating"]
        .value_counts()
        .reset_index()
    )

    rating_data.columns = ["Rating", "Count"]

    fig = px.bar(
        rating_data,
        x="Rating",
        y="Count",
        color="Count",
        title="Ratings Distribution",
        color_continuous_scale="Reds"
    )

    st.plotly_chart(fig, use_container_width=True)

# -------------------------------------------------------

col3, col4 = st.columns(2)

# Release Year Trend
with col3:

    year_data = (
        filtered_df["release_year"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    year_data.columns = ["Release Year", "Titles"]

    fig = px.line(
        year_data,
        x="Release Year",
        y="Titles",
        markers=True,
        title="Content Released Over Years"
    )

    st.plotly_chart(fig, use_container_width=True)


# Top Countries
with col4:

    country_data = (
        filtered_df["country"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    country_data.columns = ["Country", "Titles"]

    fig = px.bar(
        country_data,
        x="Titles",
        y="Country",
        orientation="h",
        color="Titles",
        title="Top 10 Countries",
        color_continuous_scale="Reds"
    )

    st.plotly_chart(fig, use_container_width=True)

# -------------------------------------------------------

col5, col6 = st.columns(2)

# Top Genres
with col5:

    genre = (
        filtered_df["listed_in"]
        .str.split(", ")
        .explode()
        .value_counts()
        .head(10)
        .reset_index()
    )

    genre.columns = ["Genre", "Count"]

    fig = px.bar(
        genre,
        x="Genre",
        y="Count",
        color="Count",
        title="Top 10 Genres",
        color_continuous_scale="Reds"
    )

    st.plotly_chart(fig, use_container_width=True)


# Top Directors
with col6:

    director = (
        filtered_df[filtered_df["director"] != "Unknown"]["director"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    director.columns = ["Director", "Titles"]

    fig = px.bar(
        director,
        x="Titles",
        y="Director",
        orientation="h",
        color="Titles",
        title="Top 10 Directors",
        color_continuous_scale="Reds"
    )

    st.plotly_chart(fig, use_container_width=True)

# -------------------------------------------------------

st.subheader("📊 Duration Distribution")

movie_duration = filtered_df[
    filtered_df["type"] == "Movie"
].copy()

movie_duration["Minutes"] = (
    movie_duration["duration"]
    .str.extract(r"(\d+)")
)

movie_duration = movie_duration.dropna()

movie_duration["Minutes"] = movie_duration["Minutes"].astype(int)

fig = px.histogram(
    movie_duration,
    x="Minutes",
    nbins=25,
    title="Movie Duration Distribution"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
# ============================================================
# DATASET EXPLORER
# ============================================================

st.header("📂 Dataset Explorer")

search = st.text_input(
    "🔍 Search Movie / TV Show",
    placeholder="Enter title..."
)

display_df = filtered_df.copy()

if search:
    display_df = display_df[
        display_df["title"]
        .str.contains(search, case=False, na=False)
    ]

st.dataframe(
    display_df,
    use_container_width=True,
    height=500
)

# ============================================================
# DOWNLOAD DATASET
# ============================================================

csv = display_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Filtered Dataset",
    data=csv,
    file_name="filtered_netflix_dataset.csv",
    mime="text/csv"
)

st.markdown("---")

# ============================================================
# DATASET STATISTICS
# ============================================================

st.header("📊 Dataset Statistics")

left, right = st.columns(2)

with left:

    st.write("### Numeric Summary")

    st.dataframe(
        display_df.describe(include="all"),
        use_container_width=True
    )

with right:

    st.write("### Missing Values")

    missing = display_df.isnull().sum().reset_index()

    missing.columns = ["Column", "Missing Values"]

    st.dataframe(
        missing,
        use_container_width=True
    )

st.markdown("---")

# ============================================================
# BUSINESS INSIGHTS
# ============================================================

st.header("💡 Business Insights")

top_country = (
    filtered_df["country"]
    .value_counts()
    .idxmax()
)

top_genre = (
    filtered_df["listed_in"]
    .str.split(", ")
    .explode()
    .value_counts()
    .idxmax()
)

top_rating = (
    filtered_df["rating"]
    .value_counts()
    .idxmax()
)

movie_percentage = round(
    (total_movies / total_titles) * 100,
    2
)

tv_percentage = round(
    (total_tvshows / total_titles) * 100,
    2
)

st.success(f"""
🌍 Country with the highest Netflix content: **{top_country}**

🎭 Most Popular Genre: **{top_genre}**

⭐ Most Common Rating: **{top_rating}**

🎬 Movies represent **{movie_percentage}%** of the available content.

📺 TV Shows represent **{tv_percentage}%** of the available content.
""")

st.markdown("---")

# ============================================================
# RECOMMENDATIONS
# ============================================================

st.header("📌 Key Observations")

st.info("""
• Netflix contains significantly more Movies than TV Shows.

• Drama, International Movies and Comedies dominate the platform.

• Content production has increased rapidly after 2015.

• The United States contributes the largest amount of content.

• TV-MA and TV-14 are among the most frequently assigned ratings.

• Interactive dashboards help identify trends, regional distribution,
  and content preferences efficiently.
""")

st.markdown("---")
# ============================================================
# WORLD MAP (OPTIONAL)
# ============================================================

st.header("🌍 Netflix Content by Country")

country_map = (
    filtered_df["country"]
    .str.split(", ")
    .explode()
    .value_counts()
    .reset_index()
)

country_map.columns = ["country", "titles"]

fig = px.choropleth(
    country_map,
    locations="country",
    locationmode="country names",
    color="titles",
    color_continuous_scale="Reds",
    title="Netflix Content Distribution Across Countries"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# ============================================================
# ABOUT PROJECT
# ============================================================

st.header("📖 About This Project")

st.markdown("""
### Netflix Data Visualization Dashboard

This project was developed as part of the **CodeAlpha Data Analytics Internship – Task 2**.

The dashboard transforms raw Netflix data into meaningful visualizations and business insights.

### Objectives

- Analyze Netflix Movies & TV Shows
- Visualize trends and patterns
- Build an interactive dashboard
- Support data-driven decision making

### Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- Matplotlib
- Seaborn
""")

st.markdown("---")

# ============================================================
# ABOUT DEVELOPER
# ============================================================

st.header("👩‍💻 About the Developer")

st.markdown("""
### Lisika Karunakaran

**B.Tech Artificial Intelligence & Data Science**

Passionate about:

- Artificial Intelligence
- Data Analytics
- Machine Learning
- Deep Learning
- Data Visualization
- Business Intelligence

This project demonstrates practical skills in data preprocessing,
interactive visualization, and dashboard development using Python.
""")

st.markdown("---")

# ============================================================
# CONTACT
# ============================================================

st.header("🔗 Connect")

col1, col2 = st.columns(2)

with col1:
    st.link_button(
        "GitHub Repository",
        "https://github.com/LisikaKarunakaran"
    )

with col2:
    st.link_button(
        "LinkedIn Profile",
        "https://www.linkedin.com/in/lisika-k-3828902a4"
    )

st.markdown("---")

# ============================================================
# PROJECT INFORMATION
# ============================================================

st.header("📌 Project Information")

project_info = {
    "Project Name": "Netflix Data Visualization Dashboard",
    "Internship": "CodeAlpha Data Analytics Internship",
    "Task": "Task 2",
    "Language": "Python",
    "Framework": "Streamlit",
    "Visualization": "Plotly, Matplotlib, Seaborn",
    "Dataset": "Netflix Movies & TV Shows",
    "Developer": "Lisika Karunakaran"
}

st.table(pd.DataFrame(project_info.items(), columns=["Property", "Value"]))

st.markdown("---")

# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
---
<div style='text-align:center;'>

### 🎬 Netflix Data Visualization Dashboard

**Developed by Lisika Karunakaran**

CodeAlpha Data Analytics Internship - Task 2

Python • Streamlit • Pandas • Plotly • Matplotlib • Seaborn

© 2026 All Rights Reserved

</div>
""",
unsafe_allow_html=True
)