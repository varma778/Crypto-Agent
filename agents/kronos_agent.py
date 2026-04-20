import random

from agents.base import Agent

try:
    import kronos
    KRONOS_AVAILABLE = True
except ImportError:
    KRONOS_AVAILABLE = False


class KronosAgent(Agent):
    """Generates UP/DOWN prediction with probability using Kronos or mock fallback."""

    def run(self, asset: str) -> dict:
        self.logger.info("Running KronosAgent for asset: %s", asset)

        if KRONOS_AVAILABLE:
            prediction, probability = self._kronos_predict(asset)
            source = "kronos"
        else:
            self.logger.warning("Kronos not available, using mock prediction")
            prediction, probability = self._mock_predict()
            source = "mock"

        self.logger.info("Prediction: %s | Probability: %.2f | Source: %s",
                         prediction, probability, source)
        return {
            "asset": asset,
            "prediction": prediction,
            "probability": probability,
            "source": source,
        }

    def _kronos_predict(self, asset: str) -> tuple[str, float]:
        try:
            result = kronos.predict(asset)
            prediction = result.get("direction", random.choice(["UP", "DOWN"]))
            probability = float(result.get("probability", random.uniform(0.50, 0.80)))
            return prediction, round(probability, 2)
        except Exception as e:
            self.logger.error("Kronos prediction failed: %s — falling back to mock", e)
            return self._mock_predict()

    def _mock_predict(self) -> tuple[str, float]:
        return random.choice(["UP", "DOWN"]), round(random.uniform(0.50, 0.80), 2)
