import sqlite3
from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px


# Page settings
st.set_page_config(
    page_title="World Weather Dashboard",
    page_icon="🌤️",
    layout="wide"
)


# Load cleaned weather data from the SQLite database
database_path = Path(__file__).parent / "weather.db"

conn = sqlite3.connect(database_path)

weather_df = pd.read_sql_query(
    "SELECT * FROM weather_clean",
    conn
)

conn.close()


# Main dashboard title and instructions
st.title("🌤️ World Weather Dashboard")

st.write(
    "Explore current temperatures, wind speeds, and weather "
    "conditions for cities around the world."
)


# Sidebar filter
st.sidebar.header("Filter Options")

country_options = ["All Countries"] + sorted(
    weather_df["country"].dropna().unique().tolist()
)

selected_country = st.sidebar.selectbox(
    "Select a country",
    country_options
)


# Filter the data based on the selected country
if selected_country == "All Countries":
    filtered_df = weather_df.copy()
else:
    filtered_df = weather_df[
        weather_df["country"] == selected_country
    ].copy()


# Display key numbers using metrics
st.subheader("Weather Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Cities Displayed",
        len(filtered_df)
    )

with col2:
    average_temperature = filtered_df["temperature_f"].mean()

    st.metric(
        "Average Temperature",
        f"{average_temperature:.1f} °F"
    )

with col3:
    average_wind = filtered_df["wind_mph"].mean()

    st.metric(
        "Average Wind Speed",
        f"{average_wind:.1f} mph"
    )


# Visualization 1: Temperature by city
st.subheader("Highest Temperatures by City")

hottest_cities = filtered_df.nlargest(
    10,
    "temperature_f"
).sort_values("temperature_f")

temperature_chart = px.bar(
    hottest_cities,
    x="temperature_f",
    y="city",
    color="temperature_f",
    orientation="h",
    title="Top 10 Hottest Cities",
    labels={
        "temperature_f": "Temperature (°F)",
        "city": "City"
    },
    color_continuous_scale="OrRd"
)

st.plotly_chart(
    temperature_chart,
    use_container_width=True
)


# Visualization 2: Temperature distribution
st.subheader("Temperature Distribution")

distribution_chart = px.histogram(
    filtered_df,
    x="temperature_f",
    nbins=20,
    title="Distribution of City Temperatures",
    labels={
        "temperature_f": "Temperature (°F)",
        "count": "Number of Cities"
    },
    color_discrete_sequence=["steelblue"]
)

st.plotly_chart(
    distribution_chart,
    use_container_width=True
)


# Visualization 3: Temperature and wind speed
st.subheader("Temperature and Wind Speed")

scatter_chart = px.scatter(
    filtered_df,
    x="temperature_f",
    y="wind_mph",
    color="condition",
    hover_name="city",
    hover_data=["country"],
    title="Temperature Compared with Wind Speed",
    labels={
        "temperature_f": "Temperature (°F)",
        "wind_mph": "Wind Speed (mph)",
        "condition": "Weather Condition"
    }
)

st.plotly_chart(
    scatter_chart,
    use_container_width=True
)


# Display the filtered data
st.subheader("Weather Data")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)