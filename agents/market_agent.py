from services.yahoo_service import YahooFinanceService


class MarketAgent:

    def __init__(self):
        self.yahoo = YahooFinanceService()

    def analyze_market(self, symbol):

        print("\nMarket Agent Started...")
        print("Fetching Live Market Data...\n")

        stock_data = self.yahoo.get_stock_data(symbol)

        if stock_data["company"] == "N/A":
            return {
                "status": False,
                "message": "Invalid Stock Symbol"
            }

        return {
            "status": True,
            "data": stock_data
        }