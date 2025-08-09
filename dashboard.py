import streamlit as st
import pandas as pd
import plotly.express as px
from preprocess import preprocess_data

df = preprocess_data('political_social_data.csv')

st.title("Political Social Media Analytics Dashboard")

# Filter
party = st.selectbox("Select Political Party", df['party'].unique())
platform = st.selectbox("Select Platform", df['platform'].unique())

filtered = df[(df['party'] == party) & (df['platform'] == platform)]

# Engagement Over Time
st.subheader(f"Engagement Over Time: {party} on {platform}")
monthly = filtered.resample('M', on='date').sum(numeric_only=True)
fig1 = px.line(monthly, y='engagement', title='Monthly Engagement Trend')
st.plotly_chart(fig1)

# Followers Growth
st.subheader(f"Followers Growth Over Time: {party}")
followers = df[df['party'] == party].groupby(['date']).mean(numeric_only=True).reset_index()
fig2 = px.line(followers, x='date', y='followers', title='Followers Growth')
st.plotly_chart(fig2)

# Overall Popularity
st.subheader("Overall Party Popularity (Total Engagement)")
popularity = df.groupby('party')['engagement'].sum().reset_index()
fig3 = px.bar(popularity, x='party', y='engagement', color='party', title='Party Popularity')
st.plotly_chart(fig3)

# Engagement Rate Distribution
st.subheader("Engagement Rate by Platform")
platform_group = df.groupby('platform')['engagement_rate'].mean().reset_index()
fig4 = px.bar(platform_group, x='platform', y='engagement_rate', title='Average Engagement Rate per Platform')
st.plotly_chart(fig4)
