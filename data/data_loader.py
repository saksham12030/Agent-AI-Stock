import json
import os

class DataLoader:
    def __init__(self, data_path="data"):
        self.data_path = data_path

    def load_json(self, filename):
        with open(os.path.join(self.data_path, filename), "r") as f:
            return json.load(f)

    def get_market_data(self):
        return self.load_json("market_data.json")

    def get_news(self):
        return self.load_json("news_data.json")["news"]

    def get_portfolios(self):
        return self.load_json("portfolios.json")["portfolios"]

    def get_portfolio(self, portfolio_id):
        return self.get_portfolios().get(portfolio_id)

    def get_sector_mapping(self):
        return self.load_json("sector_mapping.json")

    def get_historical_data(self):
        return self.load_json("historical_data.json")