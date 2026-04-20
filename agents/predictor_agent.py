import os
import random
import requests
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = "deepseek/deepseek-chat"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

# Fallback models if primary fails
FALLBACK_MODELS = [
    "openai/gpt-4o-mini",
    "meta-llama/llama-3-70b-instruct",
    "mistralai/mixtral-8x7b-instruct",
]


class PredictorAgent:
    def __init__(self):
        self.model = MODEL

    def predict_direction(self, bars):
        if not bars:
            return self._mock_predict()

        summary = self._summarize_bars(bars)

        for model in [self.model] + FALLBACK_MODELS:
            result = self._call_llm(summary, model)
            if "error" not in result:
                return result

        # All models failed — fall back to mock
        return self._mock_predict()

    def _summarize_bars(self, bars):
        """Take last 5 bars and build a short summary for the LLM."""
        recent = bars[-5:] if len(bars) >= 5 else bars
        lines = []
        for b in recent:
            lines.append(
                f"open={b.get('open')} high={b.get('high')} "
                f"low={b.get('low')} close={b.get('close')}"
            )
        return "\n".join(lines)

    def _call_llm(self, bar_summary, model):
        if not OPENROUTER_API_KEY:
            return {"error": "OPENROUTER_API_KEY not set"}

        prompt = (
            f"You are a crypto trading analyst.\n"
            f"Based on these last 5 OHLC candles:\n{bar_summary}\n\n"
            f"Reply with ONLY a JSON object like:\n"
            f'{{ "direction": "UP", "score": 0.72 }}\n'
            f"direction must be UP or DOWN. score must be between 0.5 and 0.9."
        )

        try:
            response = requests.post(
                OPENROUTER_URL,
                headers={
                    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": model,
                    "messages": [{"role": "user", "content": prompt}],
                    "max_tokens": 50,
                },
                timeout=20,
            )
            response.raise_for_status()
            content = response.json()["choices"][0]["message"]["content"].strip()

            # safely parse JSON from LLM response
            import json, re
            match = re.search(r'\{.*?\}', content, re.DOTALL)
            if match:
                parsed = json.loads(match.group())
                return {
                    "direction": parsed.get("direction", "UP"),
                    "score": float(parsed.get("score", 0.65)),
                    "model": model,
                }
            return {"error": f"Could not parse LLM response: {content}"}

        except Exception as e:
            return {"error": str(e)}

    def _mock_predict(self):
        """Fallback when no API key or all models fail."""
        return {
            "direction": random.choice(["UP", "DOWN"]),
            "score": round(random.uniform(0.5, 0.8), 2),
            "model": "mock",
        }
