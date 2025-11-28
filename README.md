# Alpha Hypothesis Generator

**Generate 10+ AI-driven alpha trading hypotheses from price, volume, sentiment, and macro events.**

This project uses Google Gemini AI to intelligently analyze market data and generate novel trading alpha ideas. It then provides suggested feature engineering approaches, identifies risks, and supports backtesting validation.

---

## 🚀 Quick Start

### 1. Setup Environment

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Get Gemini API Key

1. Visit [https://ai.google.dev/](https://ai.google.dev/)
2. Click "Get API Key"
3. Copy your key and add to `.env`:

```bash
GOOGLE_API_KEY=your-api-key-here
LLM_MODEL=gemini-2.0-flash
```

### 3. Prepare Data

Add raw data files to `data/raw/`:

- `price.csv` - OHLCV data (must have `close` column)
- `volume.csv` - Trading volume
- `sentiment.csv` - News sentiment (title, description, publishedAt)
- `macro_calendar.csv` - Macro events (optional)

### 4. Run Pipeline

```bash
# Build features from raw data
python -m src.preprocessing.feature_engineering data/raw/price.csv data/raw/sentiment.csv

# Generate hypotheses via Gemini AI
python main.py
```

Output prints to terminal with generated hypotheses, feature ideas, and risks.

---

## 📁 Project Structure

```
alpha_hypothesis_generator/
├── src/
│   ├── data_ingestion/       # Load price, volume, sentiment, macro data
│   │   ├── load_data.py
│   │   ├── load_newsapi.py   # Fetch news via NewsAPI (API key required)
│   │   ├── load_tiingo.py    # Fetch price/volume via Tiingo (API key required)
│   │   └── load_macrocal.py  # Scrape macro calendar (Selenium)
│   ├── preprocessing/        # Feature engineering
│   │   └── feature_engineering.py
│   ├── llm/                  # Gemini AI integration
│   │   ├── prompt_builder.py
│   │   ├── llm_client.py
│   │   └── parse_llm_output.py
│   ├── backtesting/          # Strategy testing
│   │   ├── convert_hypothesis_to_rules.py
│   │   └── backtest.py
│   ├── evaluation/           # Rank hypotheses
│   │   └── rank_hypotheses.py
│   └── utils/
│       └── helpers.py
├── notebooks/                # Jupyter notebooks for exploration
│   ├── 01_data_overview.ipynb
│   └── 03_llm_experiments.ipynb
├── data/
│   ├── raw/                  # Input CSVs
│   └── processed/            # Parquet features
├── config/
│   └── settings.yaml
├── main.py                   # Entry point
├── requirements.txt
├── .env                      # API keys (git ignored)
├── .gitignore
└── README.md
```

---

## 🔄 Pipeline Flow

1. **Data Ingestion** → Load price, volume, sentiment, macro data
2. **Feature Engineering** → Build returns, volatility, sentiment scores, moving averages
3. **Prompt Construction** → Summarize market conditions
4. **LLM Call (Gemini)** → Generate 10+ alpha hypotheses + feature ideas + risks
5. **Parse Output** → Extract JSON hypotheses
6. **Display Results** → Print to terminal
7. **(Optional) Backtesting** → Validate hypotheses on historical data

---

## 📊 Example Output

````
LLM Response preview: ```json
{
  "hypotheses": [
    {
      "id": 1,
      "title": "Volatility Spike Fade",
      "description": "Exploits the tendency for volatility spikes to revert...",
      "tags": ["volatility", "mean reversion", "macro"],
      "sample_rule": "Short when vol > 2 std, cover on mean reversion",
      "expected_failures": ["Persistent high vol regimes", "Black swan events"]
    },
    ...
  ],
  "feature_ideas": ["Volume-price correlation", "Sentiment momentum"],
  "risks": ["Regime changes", "Data quality issues"]
}
````

---

## 🛠 Configuration

Edit `config/settings.yaml`:

```yaml
data:
  raw_dir: data/raw
  processed_dir: data/processed

llm:
  provider: gemini
  model: gemini-2.0-flash

backtest:
  initial_cash: 100000
  commission: 0.0005
```

---

## 🧪 Optional: Backtesting

Extend `src/backtesting/backtest.py` to implement Strategy classes and validate hypotheses:

```python
from backtesting import Strategy
from src.backtesting.backtest import run_backtest

class MyAlphaStrategy(Strategy):
    def init(self):
        pass

    def next(self):
        if self.data.close[-1] > self.data.close[-20:].mean():
            if not self.position:
                self.buy()

stats = run_backtest(df, MyAlphaStrategy)
print(stats)
```

---

## 🔌 Data Sources (Optional Setup)

### News Sentiment (via NewsAPI or GNews)

```python
# In src/data_ingestion/load_newsapi.py
# Set your API key and run to fetch recent market news
python src/data_ingestion/load_newsapi.py
```

### Price & Volume (via Tiingo)

```python
# In src/data_ingestion/load_tiingo.py
# Set your API key and run to fetch OHLCV data
python src/data_ingestion/load_tiingo.py
```

### Macro Calendar (via Selenium scraping)

```python
# In src/data_ingestion/load_macrocal.py
# Scrapes Investing.com economic calendar (requires Selenium + Chrome)
python src/data_ingestion/load_macrocal.py
```

---

## 💻 IDE Recommendations

- **VS Code** (recommended) - Python extension, Jupyter support, debugging
- **PyCharm** - Full-featured IDE with integrated debugger
- **Google Colab** - Quick notebook experiments (no local setup)

---

## 📝 Notes

- **API Keys**: Store in `.env` (never commit to git)
- **Feature Engineering**: Extend `src/preprocessing/feature_engineering.py` for custom features
- **LLM Prompts**: Modify `src/llm/prompt_builder.py` for different hypothesis styles
- **Parsing**: Improve `src/llm/parse_llm_output.py` to handle edge cases
- **Backtesting**: Use `backtesting` library for quick strategy validation

---

## 📄 License

MIT

---

## 🤝 Contributing

Feel free to extend this scaffold with:

- Additional data sources (crypto, forex, commodities)
- More sophisticated feature engineering
- Integration with production backtesting frameworks (Backtrader, VectorBT)
- Real-time hypothesis generation and live trading
