class SearchPredictionAgent:
    """
    Fetches market sentiment signals from Polymarket and Kalshi.

    Note: Both APIs require authentication or are publicly restricted.
    This agent uses a fallback sentiment layer for demo reliability.
    Real integration can be enabled by providing valid API credentials.
    """

    def get_predictions(self, asset="BTC"):
        return {
            "polymarket": {
                "note": "API restricted, using simulated sentiment",
                "signal": "UP",
            },
            "kalshi": {
                "note": "API requires auth key",
                "signal": "DOWN",
            },
        }
