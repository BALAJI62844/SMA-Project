import streamlit as st
import pandas as pd
import altair as alt

# Load and preprocess
df = pd.read_csv("ipl_fan_data.csv")
df['timestamp'] = pd.to_datetime(df['timestamp'])
df['year'] = df['timestamp'].dt.year
df['month'] = df['timestamp'].dt.to_period('M')

st.title("📈 Fan Behavior Dashboard in IPL")

# Sidebar filter
team_filter = st.sidebar.multiselect("Select Teams", options=df['team'].unique(), default=df['team'].unique())

# Filtered Data
filtered_df = df[df['team'].isin(team_filter)]

# 1. Loyal vs Toxic fans
st.subheader("Loyal vs Toxic Fan Distribution")
sentiment_count = filtered_df.groupby(['team', 'fan_sentiment']).size().reset_index(name='count')
bar_chart = alt.Chart(sentiment_count).mark_bar().encode(
    x='team:N',
    y='count:Q',
    color='fan_sentiment:N',
    tooltip=['team', 'fan_sentiment', 'count']
).properties(width=700)
st.altair_chart(bar_chart)

# 2. Time series of team growth
st.subheader("📆 Fan Activity Over Time")
monthly_activity = filtered_df.groupby(['month', 'team']).size().reset_index(name='posts')
line_chart = alt.Chart(monthly_activity).mark_line().encode(
    x='month:T',
    y='posts:Q',
    color='team:N',
    tooltip=['month', 'team', 'posts']
).properties(width=700)
st.altair_chart(line_chart)

# 3. Post reach performance
st.subheader("📣 Post Reach Effectiveness")
reach_df = filtered_df.groupby(['team'])['reach'].mean().reset_index()
reach_chart = alt.Chart(reach_df).mark_bar().encode(
    x='team:N',
    y='reach:Q',
    color='team:N',
    tooltip=['team', 'reach']
).properties(width=700)
st.altair_chart(reach_chart)

# 4. Platform-wise fan engagement
st.subheader("💬 Fan Engagement by Platform")
platform_engagement = filtered_df.groupby(['platform'])['engagement'].mean().reset_index()
engage_chart = alt.Chart(platform_engagement).mark_bar().encode(
    x='platform:N',
    y='engagement:Q',
    color='platform:N',
    tooltip=['platform', 'engagement']
).properties(width=700)
st.altair_chart(engage_chart)
