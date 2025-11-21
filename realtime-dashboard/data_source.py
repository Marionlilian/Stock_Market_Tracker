import requests
import pandas as pd
from datetime import datetime
import streamlit as st




class DataSource:
    def __init__(self):
        self.crypto_url = "https://api.coingecko.com/api/v3/simple/price"

    def get_crypto_prices(self):
        """
        Returns a DataFrame with columns: name, price, change, time
        """
        params = {
            "ids": "bitcoin,ethereum,cardano",
            "vs_currencies": "usd",
            "include_24hr_change": "true"
        }

        try:
            response = requests.get(self.crypto_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()

            crypto_list = []
            for coin_name, coin_info in data.items():
                crypto_list.append({
                    "name": coin_name.title(),
                    "price": coin_info.get("usd", 0),
                    "change": coin_info.get("usd_24h_change", 0),
                    "time": datetime.now(),
                })

            return pd.DataFrame(crypto_list)

        except Exception as e:
            st.error(f"Error fetching crypto data: {e}")
            return pd.DataFrame()

    def get_sample_weather(self):
        """
        Replace this with a real weather API if needed.
        """
        return {
            "temperature": 22,
            "humidity": 65,
            "city": "London",
            "description": "Sunny",
            "time": datetime.now(),
        }
