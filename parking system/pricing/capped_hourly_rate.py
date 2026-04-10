from pricing.pricing_strategy import PricingStrategy

class CappedHourlyRate(PricingStrategy):
    def __init__(self,rate,cap):
        self.rate=rate
        self.cap=cap
    def calculate_price(self, hours):
        total= hours* self.rate
        return min(total,self.cap)
