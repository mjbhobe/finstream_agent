from decimal import Decimal
from typing import List
from pydantic import BaseModel, HttpUrl


class StockData(BaseModel):
    """
    Real-time stock market data.
    All financial values are strictly strictly Decimal.
    """

    current_price: Decimal
    volume: Decimal
    moving_average_50d: Decimal


class NewsItem(BaseModel):
    """
    A single news headline/article.
    """

    title: str
    url: str


class TickerSnapshot(BaseModel):
    """
    Combined view of a ticker's market data and news.
    """

    ticker: str
    stock_data: StockData
    news: List[NewsItem]
