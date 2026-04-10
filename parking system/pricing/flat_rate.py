from pricing.pricing_strategy import PricingStrategy

class FlatRate(PricingStrategy):
    def __init__(self,flat_fee):
        self.flat_fee= flat_fee

    def calculate_price(self, hours):
        return self.flat_fee
