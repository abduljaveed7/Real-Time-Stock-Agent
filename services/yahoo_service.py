import yfinance as yf


class YahooFinanceService:

    def get_stock_data(self, symbol):

        stock = yf.Ticker(symbol)

        info = stock.info

        return {
            "company": info.get("longName", "N/A"),
            "symbol": symbol,
            "current_price": info.get("currentPrice", "N/A"),
            "previous_close": info.get("previousClose", "N/A"),
            "open": info.get("open", "N/A"),
            "day_high": info.get("dayHigh", "N/A"),
            "day_low": info.get("dayLow", "N/A"),
            "volume": info.get("volume", "N/A"),
            "market_cap": info.get("marketCap", "N/A")
        }