import os
import requests
from dotenv import load_dotenv

load_dotenv()

APIFY_TOKEN = os.getenv("APIFY_API_TOKEN")


class DataFetcherAgent:
    def __init__(self):
        self.base_url = "https://api.apify.com/v2"
        self.run_actor = (
            f"{self.base_url}/acts/apify~crypto-price-history/run-sync"
            f"?token={APIFY_TOKEN}"
        )

    def fetch_prices(self, symbol="BTC", limit=1000):
        if not APIFY_TOKEN:
            return {"error": "APIFY_API_TOKEN not set in .env"}

        payload = {
            "symbol": symbol,
            "granularity": "5m",  # 5 minute candles
            "limit": limit,
        }

        try:
            response = requests.post(self.run_actor, json=payload, timeout=60)
            if response.status_code != 200:
                return {"error": "Apify error", "details": response.text}
            return response.json()
        except requests.exceptions.Timeout:
            return {"error": "Request timed out"}
        except requests.exceptions.RequestException as e:
            return {"error": "Request failed", "details": str(e)}
