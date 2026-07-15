class RecommendationAgent:

    def recommend(self, market_data, trend_data, risk_data):

        current_price = market_data["current_price"]
        trend = trend_data["trend"]
        risk = risk_data["risk"]

        if trend == "Bullish" and risk == "Low":
            recommendation = "BUY"
            reason = (
                "✓ Stock price is above the 30-Day Average.\n"
                "✓ Trend is Bullish.\n"
                "✓ Risk is Low.\n"
                "✓ Good opportunity to Buy."
            )

        elif trend == "Bullish" and risk == "Medium":
            recommendation = "BUY"
            reason = (
                "✓ Stock is performing well.\n"
                "✓ Trend is Bullish.\n"
                "✓ Risk is Moderate.\n"
                "✓ Suitable for long-term investment."
            )

        elif trend == "Bullish" and risk == "High":
            recommendation = "HOLD"
            reason = (
                "✓ Trend is Bullish.\n"
                "✓ Volatility is High.\n"
                "✓ Wait for the price to stabilize before investing."
            )

        elif trend == "Bearish" and risk == "Low":
            recommendation = "HOLD"
            reason = (
                "✓ Trend is Bearish.\n"
                "✓ Risk is Low.\n"
                "✓ Wait for trend confirmation."
            )

        elif trend == "Bearish" and risk == "Medium":
            recommendation = "SELL"
            reason = (
                "✓ Trend is Bearish.\n"
                "✓ Risk is Moderate.\n"
                "✓ Consider booking profits."
            )

        elif trend == "Bearish" and risk == "High":
            recommendation = "SELL"
            reason = (
                "✓ Trend is Bearish.\n"
                "✓ High Volatility.\n"
                "✓ High probability of further downside."
            )

        else:
            recommendation = "HOLD"
            reason = (
                "✓ Market conditions are uncertain.\n"
                "✓ Wait for a better opportunity."
            )

        return {
            "status": True,
            "current_price": current_price,
            "trend": trend,
            "risk": risk,
            "recommendation": recommendation,
            "reason": reason
        }