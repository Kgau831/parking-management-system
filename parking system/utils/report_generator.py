#It analyzes theh data and creates a report
from utils.data_manager import DataManager

class ReportGenerator:
    def __init__(self):
        self.dm= DataManager()

    def generate_mall_report(self):
        records= self.dm.load_parking_records()
        payments= self.dm.load_payments()

        num_vehicles=len(records)
        total=0
        for payment in payments:
            total += payment["amount_paid"]

        print("Number of vehicles parked: ",num_vehicles)
        print(" Total revenue: R ",total)

    def generate_owner_report(self):
        payments=self.dm.load_payments()

        revenue_by_mall={}
        for payment in payments:
            mall_name=payment["mall"]

            if mall_name not in revenue_by_mall:
                revenue_by_mall[mall_name]=0

            revenue_by_mall[mall_name] += payment["amount_paid"]
            
        if not revenue_by_mall:
            print("No payments recorded yet")
        
        else:
            top_mall= max(revenue_by_mall,key=revenue_by_mall.get)
            print(" The top earning mall: ",top_mall)
            print(" The total revenue for each mall: ",revenue_by_mall)
