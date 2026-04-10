from models.vehicle import Vehicle
from models.mall import Mall

class ParkingRecord:
    def __init__(self,vehicle,mall,entry_time,exit_time,duration):
        self.vehicle= vehicle
        self.mall= mall
        self.entry_time= entry_time
        self.exit_time= exit_time
        self.duration= duration
