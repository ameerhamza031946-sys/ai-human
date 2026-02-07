import streamlit as st
import pandas as pd
import plotly.express as px

# Load the CSV data
df = pd.read_csv('ai_human_detection_v1.csv')

# Title of the dashboard
st.title('AI & Human Detection Dashboard')

# Display key metrics
total_entries = len(df)
human_count = df[df['human_or_ai'] == 'human'].shape[0]
ai_count = df[df['human_or_ai'] == 'ai'].shape[0]

col1, col2, col3 = st.columns(3)
col1.metric('Total Entries', total_entries)
col2.metric('Human Texts', human_count)
col3.metric('AI Texts', ai_count)

# Pie chart for Human vs AI distribution
fig_pie = px.pie(df, names='human_or_ai', title='Human vs AI Distribution')
st.plotly_chart(fig_pie)

# Bar chart for Domain distribution
domain_counts = df['domain'].value_counts().reset_index()
domain_counts.columns = ['Domain', 'Count']
fig_bar_domain = px.bar(domain_counts, x='Domain', y='Count', title='Domain Distribution')
st.plotly_chart(fig_bar_domain)

# Bar chart for Language distribution
lang_counts = df['language'].value_counts().reset_index()
lang_counts.columns = ['Language', 'Count']
fig_bar_lang = px.bar(lang_counts, x='Language', y='Count', title='Language Distribution')
st.plotly_chart(fig_bar_lang)

# Data table for browsing the data
st.header('Data Table')
st.dataframe(df)

