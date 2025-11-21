import time
from datetime import datetime
import streamlit as st

from data_source import DataSource
from chart import ChartCreator


st.set_page_config(
    page_title="My Real-Time Dashboard",
    page_icon="📊",
    layout="wide",
)

st.title("📊 My First Real-Time Dashboard")
st.write("Welcome to live data visualization!")
st.markdown("---")


st.sidebar.header("Dashboard Settings")
auto_refresh = st.sidebar.checkbox("Enable Auto Refresh", value=True)
refresh_interval = st.sidebar.slider("Refresh Every (seconds)", 2, 60, 10)

st.sidebar.write("### Dashboard Features")
st.sidebar.write("- Live crypto prices")
st.sidebar.write("- Sample weather data")
st.sidebar.write("- Auto updates")


data_source = DataSource()
chart_creator = ChartCreator()


status_box = st.empty()
crypto_chart_box = st.empty()
weather_box = st.empty()

update_count = 0

def update_dashboard():
    global update_count
    update_count += 1

    crypto_df = data_source.get_crypto_prices()
    weather = data_source.get_sample_weather()

    
    status_box.info(f"Last Update #{update_count} — {datetime.now().strftime('%H:%M:%S')}")

   
    fig = chart_creator.create_crypto_chart(crypto_df)
    crypto_chart_box.plotly_chart(fig, use_container_width=True, key="crypto_chart")


 
    with weather_box:
        st.subheader("🌤 Weather Information")
        chart_creator.create_weather_display(weather)



if auto_refresh:
    while True:
        update_dashboard()
        time.sleep(refresh_interval)
else:
    update_dashboard()
