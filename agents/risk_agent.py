import yfinance as yf


class RiskAgent:

    def calculate_risk(self, symbol):

        stock = yf.Ticker(symbol)

        history = stock.history(period="30d")

        if history.empty:
            return {
                "status": False,
                "message": "No historical data found."
            }

        # Daily percentage returns
        returns = history["Close"].pct_change().dropna()

        volatility = returns.std() * 100

        if volatility < 1:
            risk = "Low"

        elif volatility < 2:
            risk = "Medium"

        else:
            risk = "High"

        return {
            "status": True,
            "volatility": round(volatility, 2),
            "risk": risk,
            "highest_price": round(history["High"].max(), 2),
            "lowest_price": round(history["Low"].min(), 2)
        }