# Spec: Portfolio Ingestion Module

## Goal
Fetch real-time stock data and news headlines for a list of tickers.

## Functional Requirements
1. Class `MarketDataIngestor` should accept a list of strings (tickers).
2. Method `fetch_all()` should return a dictionary of Pydantic models.
3. Use `yfinance` for: Current Price, Volume, and 50-day Moving Average.
4. Use LangChain's `DuckDuckGoSearchRun` to find the 5 latest news headlines.

## Technical Constraints
- Financial values must be `decimal.Decimal`.
- Use `asyncio` for the news fetching to avoid blocking.
- Log all API failures; do not crash if one ticker fails.