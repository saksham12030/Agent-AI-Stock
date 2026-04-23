from data.data_loader import DataLoader
from layers.market_intelligence import MarketIntelligence
loader = DataLoader()

market = loader.get_market_data()
news = loader.get_news()

print("Market keys:", market.keys())
print("News count:", len(news))
mi = MarketIntelligence(market, news)
print("Market Sentiment:", mi.get_market_sentiment())
print("Worst Sector:", mi.get_sector_trends()[0])
print("Market Structure:", mi.get_market_structure())
print("Top Movers:", mi.get_top_movers())