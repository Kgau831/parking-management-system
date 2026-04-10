from  models.mall import Mall
from models.vehicle import Vehicle

class Payment:
    def __init__(self,vehicle,amount_paid,payment_time,mall):
        self.vehicle= vehicle
        self.amount_paid= amount_paid
        self.payment_time= payment_time
        self.mall= mall
        