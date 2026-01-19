# Implementation Plan: Portfolio Ingestion Module

## Goal
Implement the `MarketDataIngestor` to fetch stock data (yfinance) and news (DuckDuckGo) for a list of tickers, adhering to strict financial precision rules.

## Proposed Module Structure (`src/ingestion/`)

1.  **`src/ingestion/models.py`**
    *   **Purpose**: Define Pydantic models for type safety and validation.
    *   **Models**:
        *   `StockData`: Attributes for `current_price`, `volume`, `moving_average_50d`. (All values **must** be `decimal.Decimal`).
        *   `NewsItem`: Attributes for `title`, `url`.
        *   `TickerSnapshot`: Combines `ticker`, `StockData`, and `List[NewsItem]`.

2.  **`src/ingestion/ingestor.py`**
    *   **Purpose**: Core logic for fetching data.
    *   **Class**: `MarketDataIngestor`
    *   **Methods**:
        *   `fetch_all(tickers: List[str]) -> Dict[str, TickerSnapshot]`
        *   `_fetch_price_data(ticker: str)`: Wrapper around `yfinance` Ticket object.
        *   `_fetch_news(ticker: str)`: Async wrapper around LangChain's DDG tool.

3.  **`src/ingestion/__init__.py`**
    *   **Purpose**: Expose `MarketDataIngestor` for easier imports.

## Decimal Conversion Strategy

The Constitution strictly forbids floats for currency. However, `yfinance` returns native Python `float` or `numpy.float`.

**Strategy**:
We will convert values immediately upon receipt using string intermediate representation to avoid floating-point precision issues.

```python
from decimal import Decimal

# UNSAFE (Do not use): Decimal(float_value) -> can introduce artifacts
# SAFE: Decimal(str(float_value))

def safe_decimal(value: float) -> Decimal:
    return Decimal(str(value))
```

We will apply this transformation to Price, Volume, and Moving Averages before they are stored in the Pydantic models.

## Error Handling
- Each ticker processing will be wrapped in a `try-except` block.
- Failures for one ticker will be logged (using standard `logging`), and the loop will continue to the next ticker.
- The result will simply explicitly exclude the failed ticker or return a partial result (dict key missing).

## Dependencies
- `yfinance`
- `duckduckgo-search` (or `langchain_community` equivalent)
- `pydantic`
