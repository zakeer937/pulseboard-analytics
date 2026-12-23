import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# --- PAGE CONFIG ---
st.set_page_config(page_title="PulseBoard | Global Life Expectancy", layout="wide", page_icon="🌍")

# --- LOAD DATA (Cached for performance) ---
@st.cache_data
def load_data():
    df = pd.read_csv('data/processed/cleaned_life_expectancy.csv')
    # Standardize column names again just to be safe
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    return df

df = load_data()

# --- SIDEBAR FILTERS ---
st.sidebar.header("Dashboard Filters")

# 1. Development Status
status_options = df['status'].unique().tolist()
selected_status = st.sidebar.multiselect("Development Status", status_options, default=status_options)

# Filter by status first to update country options
df_status_filtered = df[df['status'].isin(selected_status)]

# 2. Country selector
country_options = sorted(df_status_filtered['country'].unique().tolist())
selected_countries = st.sidebar.multiselect("Select Countries", country_options, default=country_options[:10])

# 3. Year range slider
min_year, max_year = int(df['year'].min()), int(df['year'].max())
selected_years = st.sidebar.slider("Year Range", min_year, max_year, (min_year, max_year))

# Apply all filters
df_filtered = df_status_filtered[
    (df_status_filtered['country'].isin(selected_countries)) &
    (df_status_filtered['year'].between(selected_years[0], selected_years[1]))
]

# --- MAIN HEADER ---
st.title("🌍 Global Life Expectancy Dashboard")
st.markdown("Interactive exploration of WHO health data across countries and years. Built with cleaned data from Week 2.")

# --- METRIC CARDS ---
if not df_filtered.empty:
    avg_le = df_filtered['life_expectancy'].mean()
    top_row = df_filtered.loc[df_filtered['life_expectancy'].idxmax()]
    top_country = top_row['country']
    top_le = top_row['life_expectancy']
    latest_year = int(df_filtered['year'].max())
    total_countries = df_filtered['country'].nunique()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Avg Life Expectancy", f"{avg_le:.1f} yrs")
    col2.metric("Top Country", f"{top_country}", f"{top_le:.1f} yrs")
    col3.metric("Latest Year", str(latest_year))
    col4.metric("Countries Selected", str(total_countries))
else:
    st.warning("No data matches the current filters. Please broaden your selection.")
    st.stop()

st.divider()

# --- CHARTS SECTION ---
st.subheader("📊 Interactive Visualizations")

# Row 1: Trend Line & Bar Chart
c1, c2 = st.columns(2)

with c1:
    yearly_avg = df_filtered.groupby('year')['life_expectancy'].mean().reset_index()
    fig_line = px.line(yearly_avg, x='year', y='life_expectancy', 
                       title='Global Average Life Expectancy Over Time',
                       labels={'year': 'Year', 'life_expectancy': 'Avg Life Expectancy (Years)'},
                       markers=True)
    st.plotly_chart(fig_line, use_container_width=True)

with c2:
    status_avg = df_filtered.groupby('status')['life_expectancy'].mean().reset_index()
    fig_bar = px.bar(status_avg, x='status', y='life_expectancy', color='status',
                     title='Average Life Expectancy: Developed vs Developing',
                     labels={'status': 'Status', 'life_expectancy': 'Avg Life Expectancy (Years)'})
    st.plotly_chart(fig_bar, use_container_width=True)

# Row 2: Scatter Plot & Correlation Heatmap
c3, c4 = st.columns(2)

with c3:
    if 'gdp' in df_filtered.columns:
        fig_scatter = px.scatter(df_filtered, x='gdp', y='life_expectancy', color='status',
                                 hover_name='country', log_x=True,
                                 title='GDP vs Life Expectancy',
                                 labels={'gdp': 'GDP (Log Scale)', 'life_expectancy': 'Life Expectancy (Years)'})
        st.plotly_chart(fig_scatter, use_container_width=True)

with c4:
    numeric_df = df_filtered.select_dtypes(include=['float64', 'int64'])
    if not numeric_df.empty:
        corr = numeric_df.corr()
        fig_heat = px.imshow(corr, text_auto='.2f', aspect='auto',
                             color_continuous_scale='RdBu_r', zmin=-1, zmax=1,
                             title='Correlation Heatmap')
        st.plotly_chart(fig_heat, use_container_width=True)

st.divider()

# --- KEY INSIGHTS SECTION ---
st.subheader("💡 Key Insights (from Week 3 Analysis)")
st.markdown("""
Based on the correlation and trend analysis of the cleaned WHO dataset:

1. **Education Drives Health:** Average years of schooling shows the strongest positive association with life expectancy (r ≈ 0.71). More education correlates with better health outcomes.
2. **Major Health Threats:** Adult mortality (r ≈ -0.70) and HIV/AIDS prevalence (r ≈ -0.55) are the strongest negative correlates with life expectancy.
3. **Global Progress, Uneven Gaps:** Global average life expectancy improved steadily from 2000 to 2015, but Developing countries still trail Developed countries by over a decade on average.
4. **Diminishing Returns of Wealth:** GDP is positively correlated with life expectancy, but outliers exist. Some countries live notably longer than their GDP predicts, while others fall short due to disease burden or conflict.
5. **Countries to Watch:** A small number of countries stagnated or declined over the period—warranting closer attention.
""")

st.caption("Data Source: WHO Life Expectancy Dataset | Week 4 Final Project — PulseBoard Internship")