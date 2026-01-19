from decimal import Decimal
import logging
from src.ingestion import MarketDataIngestor

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def verify():
    ingestor = MarketDataIngestor()
    tickers = ["AAPL", "NVDA"]  # Known good tickers

    logger.info(f"Fetching data for: {tickers}")
    data = ingestor.fetch_all(tickers)

    for ticker, snapshot in data.items():
        logger.info(f"--- Verification for {ticker} ---")

        # Check Types
        assert isinstance(
            snapshot.stock_data.current_price, Decimal
        ), "Price is not Decimal"
        assert isinstance(snapshot.stock_data.volume, Decimal), "Volume is not Decimal"
        assert isinstance(
            snapshot.stock_data.moving_average_50d, Decimal
        ), "MA50 is not Decimal"

        logger.info(f"Price: {snapshot.stock_data.current_price} (Decimal confirmed)")
        logger.info(f"Volume: {snapshot.stock_data.volume}")

        # Check News
        logger.info(f"News count: {len(snapshot.news)}")
        for news in snapshot.news:
            logger.info(f"  - {news.title} ({news.url})")

    print("Verification Successful!")


if __name__ == "__main__":
    verify()
