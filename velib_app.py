from pathlib import Path

import streamlit as st
import pandas as pd
import numpy as np

DATE_COLUMN = "date"

st.title('Velib Counter in Paris')

@st.cache_data
def load_data():
    data = pd.read_parquet(Path("sample_data") / "sample_train.parquet")
    data[DATE_COLUMN] = pd.to_datetime(data[DATE_COLUMN])
    return data

data_load_state = st.text('Loading data...')
data = load_data()
data_load_state.text("Done! (using st.cache_data)")

if st.checkbox('Show raw data'):
    st.subheader('Raw data')
    st.write(data)

st.subheader('Bike Count over the Year for Bd Sebastopol Station')
bc_year = data.groupby(
    pd.Grouper(freq="1w", key="date")
)[["bike_count"]].sum()
st.bar_chart(bc_year)

data["hour"] = data["date"].dt.hour

avg_per_hour = data.groupby("hour")["bike_count"].mean()

st.subheader("Average number of bikes per hour of the day")
st.bar_chart(avg_per_hour)

data["day"] = data["date"].dt.date

selected_day = st.slider(
    "Select a day",
    min_value=data["day"].min(),
    max_value=data["day"].max(),
    value=data["day"].min(),
    format="YYYY-MM-DD"
)

day_data = data[data["day"] == selected_day]

bikes_per_hour = day_data.groupby("hour")["bike_count"].sum()

st.subheader(f"Number of bikes per hour on {selected_day}")
st.bar_chart(bikes_per_hour)
