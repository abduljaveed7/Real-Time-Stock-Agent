class ReportGenerator:

    def generate(self, market, trend, risk, recommendation):

        print("\n")
        print("=" * 60)
        print("        REAL-TIME STOCK MARKET REPORT")
        print("=" * 60)

        print("\nCOMPANY DETAILS")
        print("-" * 60)

        print(f"Company          : {market['company']}")
        print(f"Symbol           : {market['symbol']}")
        print(f"Current Price    : ₹{market['current_price']}")
        print(f"Previous Close   : ₹{market['previous_close']}")
        print(f"Open Price       : ₹{market['open']}")
        print(f"Day High         : ₹{market['day_high']}")
        print(f"Day Low          : ₹{market['day_low']}")
        print(f"Volume           : {market['volume']}")
        print(f"Market Cap       : {market['market_cap']}")

        print("\nTREND ANALYSIS")
        print("-" * 60)

        print(f"Trend            : {trend['trend']}")
        print(f"Latest Price     : ₹{trend['latest_price']}")
        print(f"30-Day Average   : ₹{trend['average_price']}")
        print(f"Highest Price    : ₹{trend['highest_price']}")
        print(f"Lowest Price     : ₹{trend['lowest_price']}")

        print("\nRISK ANALYSIS")
        print("-" * 60)

        print(f"Volatility       : {risk['volatility']} %")
        print(f"Risk Level       : {risk['risk']}")

        print("\nFINAL DECISION")
        print("-" * 60)

        print(f"Recommendation   : {recommendation['recommendation']}")

        print("\nReason")
        print("-" * 60)
        print(recommendation["reason"])

        print("\nSUMMARY")
        print("-" * 60)

        print(f"Company          : {market['company']}")
        print(f"Trend            : {trend['trend']}")
        print(f"Risk             : {risk['risk']}")
        print(f"Decision         : {recommendation['recommendation']}")

        print("\n" + "=" * 60)
        print("Thank you for using the Real-Time Stock Market AI Agent")
        print("=" * 60)