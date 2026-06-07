import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Netflix Storytelling App", layout="wide")

st.title("📊 Netflix Data Storytelling App")

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# ---------------- INTRO ----------------
st.header("📌 Dataset Overview")
st.write(df.head())

# ---------------- EDA ----------------
st.header("🔍 Exploratory Data Analysis")

st.write("Missing Values:")
st.write(df.isnull().sum())

st.write("Basic Stats:")
st.write(df.describe(include='all'))

# ---------------- INSIGHTS ----------------
st.header("📊 Insights")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Movies vs TV Shows")
    fig1 = px.pie(df, names='type')
    st.plotly_chart(fig1)

with col2:
    st.subheader("Top 10 Countries")
    country = df['country'].value_counts().head(10).reset_index()
    country.columns = ['country', 'count']
    fig2 = px.bar(country, x='country', y='count')
    st.plotly_chart(fig2)

# ---------------- MORE VISUALS ----------------
st.subheader("📅 Content Over Years")
year = df['release_year'].value_counts().sort_index().reset_index()
year.columns = ['year', 'count']
fig3 = px.line(year, x='year', y='count')
st.plotly_chart(fig3)

# ---------------- CONCLUSION ----------------
st.header("📌 Conclusion")
st.write("""
- Netflix has more Movies than TV Shows
- Most content comes from few countries
- Content increased after 2015
""")