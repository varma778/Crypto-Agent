from agents.search_agent import SearchPredictionAgent
from agents.data_fetcher import DataFetcherAgent
from agents.predictor_agent import PredictorAgent
from agents.risk_agent import RiskAgent
from agents.feedback_agent import FeedbackAgent


def run_pipeline(asset="BTC"):
    print("\n🚀 Starting Multi-Agent Crypto System...\n")

    # 1️⃣ Search Agent
    search = SearchPredictionAgent()
    search_data = search.get_predictions(asset)
    print("📊 Search Data:", search_data)

    # 2️⃣ Data Fetcher (Apify)
    fetcher = DataFetcherAgent()
    bars = fetcher.fetch_prices(asset)
    print("📈 Data Fetched")

    # extract bars safely
    try:
        market_bars = bars.get("data", [])
    except Exception:
        market_bars = []

    # 3️⃣ Prediction Agent
    predictor = PredictorAgent()
    prediction = predictor.predict_direction(market_bars)
    print("🧠 Prediction:", prediction)

    # 4️⃣ Risk Agent (Kelly)
    risk = RiskAgent()
    risk_result = risk.calculate_risk(prediction)
    print("💰 Risk:", risk_result)

    # 5️⃣ Feedback Agent
    feedback = FeedbackAgent()
    feedback_result = feedback.evaluate(prediction, risk_result)
    print("🔁 Feedback:", feedback_result)

    print("\n✅ PIPELINE COMPLETED SUCCESSFULLY\n")

    return {
        "search": search_data,
        "prediction": prediction,
        "risk": risk_result,
        "feedback": feedback_result,
    }


if __name__ == "__main__":
    result = run_pipeline("BTC")
    print("\nFINAL OUTPUT:\n", result)
