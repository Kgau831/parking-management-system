from pricing.flat_rate import FlatRate
from pricing.hourly_rate import HourlyRate
from pricing.capped_hourly_rate import CappedHourlyRate

class Mall:
    def __init__(self,name,capacity,pricing_strategy):
        self.name= name
        self.capacity= capacity
        self.pricing_strategy= pricing_strategy