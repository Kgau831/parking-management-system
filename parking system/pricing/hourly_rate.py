from pricing.pricing_strategy import PricingStrategy

class HourlyRate(PricingStrategy):
    def __init__(self,rate):
        self.rate=rate

    def calculate_price(self, hours):
        return hours * self.rate