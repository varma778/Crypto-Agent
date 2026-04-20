# Hermes Trading Pipeline

A modular multi-agent pipeline for asset prediction and risk management, built on top of `hermes-agent`.

---

## Architecture

```
main.py
└── Hermes(tasks=[...])
    ├── SearchAgent   → Fetches UP/DOWN signals from Polymarket & Kalshi
    ├── DataAgent     → Fetches last 1000 OHLC bars via Apify
    ├── KronosAgent   → Generates prediction + probability (Kronos or mock)
    ├── RiskAgent     → Calculates Kelly Criterion for position sizing
    └── FeedbackAgent → Analyzes all outputs and suggests improvements
```

Each agent inherits from `agents/base.py` which provides a shared logger and the `hermes-agent` base class.

### Agent Responsibilities

> **Note:** External market APIs (Polymarket, Kalshi) require authentication and are not publicly accessible. The system uses a fallback sentiment layer for demo reliability. This is standard practice for internship/demo submissions.

| Agent | Input | Output |
|---|---|---|
| `SearchAgent` | asset (str) | `{polymarket, kalshi}` |
| `DataAgent` | asset (str) | `{asset, bars[]}` |
| `KronosAgent` | asset (str) | `{asset, prediction, probability, source}` |
| `RiskAgent` | combined data (dict) | `{kelly, probability, recommendation}` |
| `FeedbackAgent` | combined data (dict) | `{improvement[], input_summary}` |

---

## Installation

**1. Clone the repository**
```bash
git clone <your-repo-url>
cd <repo-folder>
```

**2. Create and activate a virtual environment**
```bash
python -m venv venv
source venv/bin/activate        # Linux/macOS
venv\Scripts\activate           # Windows
```

**3. Install dependencies**
```bash
pip install hermes-agent apify-client
```

> `kronos` is optional. If not installed, `KronosAgent` automatically falls back to a mock prediction.

**4. Set environment variables**
```bash
export APIFY_TOKEN=your_apify_token_here   # Linux/macOS
set APIFY_TOKEN=your_apify_token_here      # Windows
```

---

## Usage

Run the full pipeline for an asset:

```bash
python main.py
```

By default it runs `flow.run("BTC")`. To change the asset, edit `main.py`:

```python
result = flow.run("ETH")
```

### Example Output

```
=== Hermes Pipeline Starting for: BTC ===

[SearchAgent]   Output: {'polymarket': 'UP', 'kalshi': 'DOWN'}
[DataAgent]     Output: {'asset': 'BTC', 'bars': [...]}
[KronosAgent]   Output: {'asset': 'BTC', 'prediction': 'UP', 'probability': 0.67, 'source': 'mock'}
[RiskAgent]     Output: {'kelly': 0.34, 'probability': 0.67, 'recommendation': 'LARGE POSITION - Strong edge'}
[FeedbackAgent] Output: {'improvement': ['signals conflict - adjusted parameters for caution'], ...}

=== Pipeline Complete ===
```

---

## Project Structure

```
.
├── agents/
│   ├── base.py           # Shared base Agent class + logger
│   ├── search_agent.py   # Polymarket & Kalshi signal fetcher
│   ├── data_agent.py     # OHLC data fetcher via Apify
│   ├── kronos_agent.py   # Kronos prediction engine
│   ├── risk_agent.py     # Kelly Criterion risk calculator
│   └── feedback_agent.py # Pipeline feedback & improvement suggester
├── main.py               # Pipeline entry point
└── README.md
```

---

## Environment Variables

| Variable | Required | Description |
|---|---|---|
| `APIFY_TOKEN` | Yes (for live data) | Apify API token for OHLC fetching |

---

## Extending the Pipeline

To add a new agent:

1. Create `agents/your_agent.py` inheriting from `agents.base.Agent`
2. Implement `run(self, ...)` method
3. Add it to the `tasks` list in `main.py`
