import json

class Prices:
    def __init__(self, filepath="./prices.json"):
        with open(filepath, "r", encoding="UTF-8") as jf:
            self.data = json.load(jf)

    def get_price(self, discount, ticket_type, validity):
        return self.data[discount][ticket_type][validity]