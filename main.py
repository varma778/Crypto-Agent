from agents.search_agent import SearchPredictionAgent
from agents.data_fetcher import DataFetcherAgent
from agents.predictor_agent import PredictorAgent
from agents.risk_agent import RiskAgent
from agents.feedback_agent import FeedbackAgent
from rich import print
from rich.panel import Panel
from rich.table import Table


def display_final_output(data):
    print("\n")
    print(Panel.fit(
        "[bold cyan]🚀 MULTI-AGENT CRYPTO SYSTEM – FINAL REPORT[/bold cyan]",
        border_style="cyan"
    ))

    # Search Results
    table1 = Table(title="Search Signals", style="bold yellow")
    table1.add_column("Source", style="white")
    table1.add_column("Signal", style="cyan")
    table1.add_column("Note", style="green")
    for src, info in data["search"].items():
        table1.add_row(src, info["signal"], info["note"])
    print(table1)

    # Prediction
    table2 = Table(title="Model Prediction", style="bold magenta")
    table2.add_column("Direction")
    table2.add_column("Confidence Score")
    table2.add_column("Model")
    table2.add_row(
        str(data["prediction"]["direction"]),
        str(data["prediction"]["score"]),
        data["prediction"]["model"],
    )
    print(table2)

    # Risk
    table3 = Table(title="Risk Analysis (Kelly Strategy)", style="bold blue")
    table3.add_column("Win Probability")
    table3.add_column("Position Size")
    table3.add_row(
        str(data["risk"]["win_probability"]),
        str(data["risk"]["kelly_position_size"]),
    )
    print(table3)

    # Feedback
    print(Panel.fit(
        f"[bold white]Prediction:[/bold white] {data['feedback']['prediction']}\n"
        f"[bold white]Actual:[/bold white] {data['feedback']['actual']}\n"
        f"[bold red]Correct:[/bold red] {data['feedback']['correct']}\n"
        f"[bold yellow]Message:[/bold yellow] {data['feedback']['feedback']}\n"
        f"[bold cyan]Confidence Adjustment:[/bold cyan] {data['feedback']['confidence_adjustment']}\n"
        f"[bold green]Kelly Used:[/bold green] {data['feedback']['kelly_used']}",
        title="Model Feedback Summary",
        border_style="bright_white",
    ))

    print(Panel.fit(
        "[bold green]✔ PIPELINE COMPLETED SUCCESSFULLY[/bold green]",
        border_style="green"
    ))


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
    display_final_output(result)
