import plotly.graph_objects as go
import streamlit as st
from datetime import datetime


class ChartCreator:

    def create_crypto_chart(self, crypto_data):
        """
        Bar chart of crypto prices
        """
        if crypto_data is None or crypto_data.empty:
            return go.Figure()

        fig = go.Figure()

        fig.add_trace(go.Bar(
            x=crypto_data["name"],
            y=crypto_data["price"],
            text=[f"${p:.2f}" for p in crypto_data["price"]],
            textposition="auto",
            marker_color=[
                "green" if change >= 0 else "red"
                for change in crypto_data["change"]
            ],
            name="Crypto Prices"
        ))

        fig.update_layout(
            title="Live Cryptocurrency Prices",
            xaxis_title="Cryptocurrency",
            yaxis_title="Price (USD)",
            height=420,
            template="plotly_dark"
        )

        return fig

    def create_weather_display(self, weather_data):
        """
        Layout of 3 weather metrics
        """
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Temperature", f"{weather_data['temperature']}°C")

        with col2:
            st.metric("Humidity", f"{weather_data['humidity']}%")

        with col3:
            time_val = weather_data['time']
            st.metric(
                "Last Weather Update",
                time_val.strftime("%H:%M:%S"),
            )
