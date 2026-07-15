# from services.yahoo_service import YahooFinanceService

# service = YahooFinanceService()

# symbol = input("Enter Stock Symbol: ").upper()

# data = service.get_stock_data(symbol)

# print("\n===== LIVE STOCK DATA =====")

# for key, value in data.items():
#     print(f"{key}: {value}")



# from agents.market_agent import MarketAgent

# market = MarketAgent()

# symbol = input("Enter Stock Symbol: ").upper()

# result = market.analyze_market(symbol)

# if result["status"]:

#     data = result["data"]

#     print("\n========== LIVE STOCK REPORT ==========\n")

#     print("Company        :", data["company"])
#     print("Symbol         :", data["symbol"])
#     print("Current Price  :", data["current_price"])
#     print("Previous Close :", data["previous_close"])
#     print("Open           :", data["open"])
#     print("Day High       :", data["day_high"])
#     print("Day Low        :", data["day_low"])
#     print("Volume         :", data["volume"])
#     print("Market Cap     :", data["market_cap"])

# else:

#     print(result["message"])



# from agents.market_agent import MarketAgent
# from agents.analysis_agent import AnalysisAgent

# market = MarketAgent()
# analysis = AnalysisAgent()

# symbol = input("Enter Stock Symbol: ").upper()

# market_result = market.analyze_market(symbol)

# if market_result["status"]:

#     data = market_result["data"]

#     print("\n========== LIVE STOCK REPORT ==========\n")

#     print("Company        :", data["company"])
#     print("Current Price  :", data["current_price"])
#     print("Day High       :", data["day_high"])
#     print("Day Low        :", data["day_low"])

#     trend_result = analysis.analyze_trend(symbol)

#     if trend_result["status"]:

#         print("\n========== TREND ANALYSIS ==========\n")

#         print("Trend          :", trend_result["trend"])
#         print("Latest Price   :", trend_result["latest_price"])
#         print("30-Day Average :", trend_result["average_price"])
#         print("Highest Price  :", trend_result["highest_price"])
#         print("Lowest Price   :", trend_result["lowest_price"])

#     else:
#         print(trend_result["message"])

# else:
#     print(market_result["message"])




# from agents.market_agent import MarketAgent
# from agents.analysis_agent import AnalysisAgent
# from agents.risk_agent import RiskAgent
# from agents.recommendation_agent import RecommendationAgent


# def main():

#     print("=" * 60)
#     print("      REAL-TIME STOCK MARKET AI AGENT")
#     print("=" * 60)

#     # Create Agent Objects
#     market_agent = MarketAgent()
#     analysis_agent = AnalysisAgent()
#     risk_agent = RiskAgent()
#     recommendation_agent = RecommendationAgent()

#     # User Input
#     symbol = input("\nEnter Stock Symbol (Example: AAPL, TSLA, TCS.NS): ").upper()

#     # -----------------------------
#     # Market Agent
#     # -----------------------------
#     market_result = market_agent.analyze_market(symbol)

#     if not market_result["status"]:
#         print("\n❌ Invalid Stock Symbol")
#         return

#     market_data = market_result["data"]

#     print("\n========== LIVE STOCK REPORT ==========\n")

#     print(f"Company         : {market_data['company']}")
#     print(f"Symbol          : {market_data['symbol']}")
#     print(f"Current Price   : {market_data['current_price']}")
#     print(f"Previous Close  : {market_data['previous_close']}")
#     print(f"Open Price      : {market_data['open']}")
#     print(f"Day High        : {market_data['day_high']}")
#     print(f"Day Low         : {market_data['day_low']}")
#     print(f"Volume          : {market_data['volume']}")
#     print(f"Market Cap      : {market_data['market_cap']}")

#     # -----------------------------
#     # Analysis Agent
#     # -----------------------------
#     trend_result = analysis_agent.analyze_trend(symbol)

#     if trend_result["status"]:

#         print("\n========== TREND ANALYSIS ==========\n")

#         print(f"Trend           : {trend_result['trend']}")
#         print(f"Latest Price    : {trend_result['latest_price']}")
#         print(f"30-Day Average  : {trend_result['average_price']}")
#         print(f"Highest Price   : {trend_result['highest_price']}")
#         print(f"Lowest Price    : {trend_result['lowest_price']}")

#     else:
#         print(trend_result["message"])
#         return

#     # -----------------------------
#     # Risk Agent
#     # -----------------------------
#     risk_result = risk_agent.calculate_risk(symbol)

#     if risk_result["status"]:

#         print("\n========== RISK ANALYSIS ==========\n")

#         print(f"Volatility      : {risk_result['volatility']} %")
#         print(f"Risk Level      : {risk_result['risk']}")
#         print(f"30-Day High     : {risk_result['highest_price']}")
#         print(f"30-Day Low      : {risk_result['lowest_price']}")

#     else:
#         print(risk_result["message"])
#         return

#     # -----------------------------
#     # Recommendation Agent
#     # -----------------------------
#     recommendation = recommendation_agent.recommend(
#         market_data,
#         trend_result,
#         risk_result
#     )

#     print("\n========== FINAL RECOMMENDATION ==========\n")

#     print(f"Current Price   : {recommendation['current_price']}")
#     print(f"Trend           : {recommendation['trend']}")
#     print(f"Risk Level      : {recommendation['risk']}")
#     print(f"Recommendation  : {recommendation['recommendation']}")

#     print("\n" + "=" * 60)
#     print("      THANK YOU FOR USING STOCK AI AGENT")
#     print("=" * 60)


# if __name__ == "__main__":
#     main()



from agents.market_agent import MarketAgent
from agents.analysis_agent import AnalysisAgent
from agents.risk_agent import RiskAgent
from agents.recommendation_agent import RecommendationAgent
from reports.report_generator import ReportGenerator


def main():

    print("=" * 60)
    print("        REAL-TIME STOCK MARKET AI AGENT")
    print("=" * 60)

    # Create Agent Objects
    market_agent = MarketAgent()
    analysis_agent = AnalysisAgent()
    risk_agent = RiskAgent()
    recommendation_agent = RecommendationAgent()
    report_generator = ReportGenerator()

    # User Input
    symbol = input(
        "\nEnter Stock Symbol (Example: AAPL, TSLA, TCS.NS, INFY.NS): "
    ).upper()

    # -----------------------------------------
    # Market Agent
    # -----------------------------------------
    market_result = market_agent.analyze_market(symbol)

    if not market_result["status"]:
        print("\n❌ Invalid Stock Symbol")
        return

    market_data = market_result["data"]

    # -----------------------------------------
    # Analysis Agent
    # -----------------------------------------
    trend_result = analysis_agent.analyze_trend(symbol)

    if not trend_result["status"]:
        print(trend_result["message"])
        return

    # -----------------------------------------
    # Risk Agent
    # -----------------------------------------
    risk_result = risk_agent.calculate_risk(symbol)

    if not risk_result["status"]:
        print(risk_result["message"])
        return

    # -----------------------------------------
    # Recommendation Agent
    # -----------------------------------------
    recommendation_result = recommendation_agent.recommend(
        market_data,
        trend_result,
        risk_result
    )

    if not recommendation_result["status"]:
        print("Unable to generate recommendation.")
        return

    # -----------------------------------------
    # Report Generator
    # -----------------------------------------
    report_generator.generate(
        market_data,
        trend_result,
        risk_result,
        recommendation_result
    )

    print("\nThank you for using the Real-Time Stock Market AI Agent.")


if __name__ == "__main__":
    main()