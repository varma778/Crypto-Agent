import os

from dotenv import load_dotenv
from agents.base import Agent

load_dotenv()

APIFY_TOKEN = os.getenv("APIFY_TOKEN", "")
OHLC_ACTOR = "apify/ohlc-fetcher"
OHLC_LIMIT = 1000


class DataAgent(Agent):
    """Fetches OHLC bar data for an asset via Apify."""

    def __init__(self):
        super().__init__()
        self._client = None

    @property
    def client(self):
        if self._client is None:
            try:
                from apify_client import ApifyClient
                self._client = ApifyClient(APIFY_TOKEN)
                self.logger.info("Apify client initialized")
            except ImportError:
                self.logger.warning("apify_client not installed — OHLC fetch unavailable")
        return self._client

    def run(self, asset: str) -> dict:
        self.logger.info("Running DataAgent for asset: %s", asset)
        bars = self._fetch_ohlc(asset)
        self.logger.info("Fetched %d OHLC bars for %s", len(bars), asset)
        return {"asset": asset, "bars": bars}

    def _fetch_ohlc(self, asset: str) -> list:
        if self.client is None:
            self.logger.error("Apify client unavailable, returning empty bars")
            return []
        try:
            run = self.client.actor(OHLC_ACTOR).call(
                run_input={"asset": asset, "limit": OHLC_LIMIT}
            )
            return list(self.client.dataset(run["defaultDatasetId"]).iterate_items())
        except Exception as e:
            self.logger.error("OHLC fetch failed for %s: %s", asset, e)
            return []
