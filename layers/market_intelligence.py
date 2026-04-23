class MarketIntelligence:
    def __init__(self, market_data, news_data):
        self.market_data = market_data
        self.news_data = news_data

    def get_market_sentiment(self):
        nifty = self.market_data["indices"]["NIFTY50"]
        
        change = nifty["change_percent"]

        if change < -0.5:
            return "BEARISH"
        elif change > 0.5:
            return "BULLISH"
        return "NEUTRAL"
    
    def get_sector_trends(self):
        sectors = self.market_data["sector_performance"]
        
        trends = []
        for sector, data in sectors.items():
            trends.append({
                "sector": sector,
                "change": data["change_percent"],
                "sentiment": data["sentiment"]
            })
        
        return sorted(trends, key=lambda x: x["change"])
    
    def get_market_structure(self):
        sectors = self.market_data["sector_performance"]

        positive = []
        negative = []

        for sector, data in sectors.items():
            if data["change_percent"] > 0:
                positive.append(sector)
            else:
                negative.append(sector)

        return {
            "positive_sectors": positive,
            "negative_sectors": negative,
            "divergence": len(positive) > 0 and len(negative) > 0
        }
        
    def get_top_movers(self):
        sectors = self.get_sector_trends()

        return {
            "best_sector": sectors[-1],
            "worst_sector": sectors[0]
        }