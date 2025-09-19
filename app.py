import streamlit as st
import pandas as pd

# Load the CSV
jobs_df = pd.read_csv("jobs.csv", on_bad_lines='warn')
jobs_df.columns = jobs_df.columns.str.strip().str.lower()

# Combine city + state into location
if 'location' not in jobs_df.columns and 'city' in jobs_df.columns and 'state' in jobs_df.columns:
    jobs_df['location'] = jobs_df['city'].str.strip() + ", " + jobs_df['state'].str.strip()

# Drop rows with missing key info
jobs_df = jobs_df.dropna(subset=['title', 'company', 'location'])

# 🔎 Unified search input
search_query = st.text_input("Search by job title, company, or location:")

# Filter logic: match if query is in any of the three fields
if search_query:
    search_query_lower = search_query.lower()
    filtered_jobs = jobs_df[
        jobs_df['title'].str.lower().str.contains(search_query_lower) |
        jobs_df['company'].str.lower().str.contains(search_query_lower) |
        jobs_df['location'].str.lower().str.contains(search_query_lower)
    ]
else:
    filtered_jobs = jobs_df  # Show all if nothing typed

# Show results
st.write(f"### Showing {len(filtered_jobs)} job(s)")
st.dataframe(filtered_jobs)
