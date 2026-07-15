import yfinance as yf


class AnalysisAgent:

    def analyze_trend(self, symbol):

        stock = yf.Ticker(symbol)

        history = stock.history(period="30d")

        if history.empty:
            return {
                "status": False,
                "message": "No historical data found."
            }

        close_prices = history["Close"]

        latest_price = close_prices.iloc[-1]

        average_price = close_prices.mean()

        highest_price = close_prices.max()

        lowest_price = close_prices.min()

        if latest_price > average_price:
            trend = "Bullish"

        elif latest_price < average_price:
            trend = "Bearish"

        else:
            trend = "Sideways"

        return {
            "status": True,
            "trend": trend,
            "latest_price": round(latest_price, 2),
            "average_price": round(average_price, 2),
            "highest_price": round(highest_price, 2),
            "lowest_price": round(lowest_price, 2)
        }