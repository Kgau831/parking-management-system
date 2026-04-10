from models.user import User
from models.admin import Admin
from models.customer import Customer
from models.owner import Owner
from models.vehicle import Vehicle
from models.mall import Mall
from models.parking_records import ParkingRecord
from models.payment import Payment

from pricing.flat_rate import FlatRate
from pricing.capped_hourly_rate import CappedHourlyRate
from pricing.hourly_rate import HourlyRate  

from utils.data_manager import DataManager
from utils.report_generator import ReportGenerator

from datetime import datetime

class ParkingSystem:
    def __init__(self): # it loads all data
        self.dm= DataManager()
        self.report_generator= ReportGenerator()
        self.users=self.dm.load_users()
        self.malls=self.dm.load_malls()
        self.parking_records=self.dm.load_parking_records()
        self.payments=self.dm.load_payments()

    def register_user(self):
        username=input("Username: ")
        password=input("Password: ")
        role=input("Role(customer/admin/owner): ")

        if role not in ["customer", "admin", "owner"]:
            print("Invalid role. Please enter customer, admin or owner.")
            return

        if role == "admin":
            print("Available malls:")
            for mall in self.malls:
                print("-", mall["name"])
            mall_name = input("Enter your mall: ")
            new_user = {"username": username, "password": password, "role": role, "mall": mall_name}
        else:
            new_user = {"username": username, "password": password, "role": role}

        for user in self.users:
            if user["username"] == username:
                print("Username already exists. Registration failed.")
                return
                
        self.users.append(new_user)
        self.dm.save_users(self.users)
        print("User registered successfully!")

    def customer_menu(self,user):
        while True:
         print ("\n1. Vehicle Entry")
         print("2. Vehicle Exit")
         print ("3. View History")
         print("4. Pay Outstanding")
         print("5. Logout")

         choice = input("Enter your choice: ")

         if choice == "1":
            mall= self.select_mall()
            self.register_vehicle_entry(mall)

         elif choice == "2":
            self.register_vehicle_exit()
            plate = input("Enter your plate number to confirm payment: ")
            record = None
            for r in self.parking_records:
                if r["vehicle"]["plate_number"] == plate and r["exit_time"] is not None:
                    record = r
            if record:
                amount = self.calculate_payment(record)
                print("Amount due: R", amount)
                self.save_payment(record, amount)
            else:
                print("No record found.")

         elif choice == "3":
            print("\n--- Parking History ---")
            plate=input("Enter your plate number: ")
            found= False
            for record in self.parking_records:
                if record["vehicle"]["plate_number"] ==plate:
                    print("Plate:", record['vehicle']['plate_number'], "| Mall:", record['mall'], "| Entry:", record['entry_time'], "| Exit:" ,record['exit_time'])
                    found= True
            if not found:
              print("No parking history found for this plate number.")  

         elif choice == "4":
        
            print("\n--- Pay Outstanding ---")
            plate = input("Enter your plate number: ")
            found = False
            for record in self.parking_records:
                if record["vehicle"]["plate_number"] == plate and record.get("paid", False) == False and record["exit_time"] is not None:
                    amount = self.calculate_payment(record)
                    print("Mall:", record["mall"], "| Entry:", record["entry_time"], "| Amount due: R", amount)
                    print("1. Confirm payment")
                    print("2. Exit")

                    pay_choice = input("Enter your choice: ")

                    if pay_choice == "1":
                        self.save_payment(record, amount)
                        record["paid"]=True
                        self.dm.save_parking_records(self.parking_records)
                        print("Payment made successfully.")
                        
                    elif pay_choice == "2":
                        print("Payment was unsuccessful.")
                    found = True
            if not found:
                print("No outstanding balance found for this plate number.")

         elif choice == "5":
            print("Logging out...")
            break 

    def admin_menu(self,user):
        admin_mall=user["mall"]
        print( "\n Managing:", admin_mall)

        while True:
            print("\n1. Vehicles currently parked")
            print("2. Parking capacity")
            print("3. Daily parking activities")
            print("4.Logout")

            choice=input("Enter your choice: ")
            if choice=="1":
                print("\n--- Vehicles Currently Parked ---")
                found = False
                for record in self.parking_records:
                    if record["exit_time"] is None and record["mall"]==admin_mall:
                         print("Plate:", record["vehicle"]["plate_number"], "| Entry:", record["entry_time"])
                         found = True
                if not found:
                    print("No vehicles currently parked.")

            elif choice =="2":
                  print("\n--- Parking Capacity ---")
                  for mall in self.malls:
                        if mall["name"]==admin_mall:
                            capacity = mall["capacity"]
                            parked = 0
                            for record in self.parking_records:
                                if record["mall"] == admin_mall and record["exit_time"] is None:
                                    parked += 1
                            space_left = capacity - parked
                            print("Mall: ", mall["name"])
                            print("Capacity: ", capacity)
                            print("Parked: ", parked)
                            print("Space Left: ", space_left)
                

            elif choice =="3":
                    print("\n--- Daily Parking Activities ---")
                    today = datetime.now().strftime("%Y-%m-%d")
                    found = False
                    for record in self.parking_records:
                        if record["mall"]==admin_mall and record["entry_time"].startswith(today):
                                print("Plate:", record["vehicle"]["plate_number"],
                                     "| Entry:", record["entry_time"], "| Exit:", record["exit_time"])
                                found = True
                    if not found:
                        print("No parking activities today.")

            elif choice =="4":
                print("Logging out... Goodbye:)")
                break

    def owner_menu(self,user):
        while True:
            print("\n1.Total vehicles")
            print("2.Total revenue")
            print("3.Duration")
            print("4.Logout")

            choice=input("Enter your choice: ")
            if choice=="1":
                    print("\n--- Total Vehicles ---")
                    for mall in self.malls:
                        count = 0
                        for record in self.parking_records:
                            if record["mall"] == mall["name"]:
                                count += 1
                        print("Mall:", mall["name"], "| Total Vehicles:", count)
                    print("Overall Total:", len(self.parking_records))

                
            elif choice=="2":
                print("\n--- Total Revenue ---")
                overall_total = 0
                for mall in self.malls:
                     mall_total = 0
                     for payment in self.payments:
                        if payment["mall"] == mall["name"]:
                            mall_total += payment["amount_paid"]
                     print("Mall:", mall["name"], "| Revenue: R", mall_total)
                     overall_total += mall_total
                print("Overall Total Revenue: R", overall_total)
                
            elif choice=="3":
                    print("\n--- Parking Durations ---")
                    for mall in self.malls:
                        print("Mall:", mall["name"])
                        found = False
                        for record in self.parking_records:
                            if record["mall"] == mall["name"] and record["duration"] is not None:
                                print("  Plate:", record["vehicle"]["plate_number"], "| Duration:", record["duration"])
                                found = True
                        if not found:
                            print("  No completed parking sessions.")

            elif choice =="4":
                print("Logging out...")
                break

    def login_user(self): # handles user logins

        username=input("What is your name: ")
        password=input("Enter your password: ")

        for user in self.users:
            if user["username"] == username and user["password"] == password:
                return user
        print("Invalid username or password. Please try again.")
        return None
    
    def select_mall(self): #displays and select a mall
        for mall in self.malls:
            print(mall["name"])

        chosen=input("Enter mall name: ")

        for mall in self.malls:
            if mall["name"]==chosen:
                return mall
        
        return None
    
    def register_vehicle_entry(self,mall): # records a vehicle entering
        self.mall= mall
        # count vehicles currently parked at this mall
        current_parked = sum(1 for r in self.parking_records if r["mall"] == mall["name"] and r["exit_time"] is None)

        # get mall capacity
        mall_capacity = mall["capacity"]

        if current_parked >= mall_capacity:
            print("Sorry, the parking at", mall["name"], "is full!")
            return

        plate_number=input("Enter plate number: ")
        vehicle_type=input("Enter vehicle name: ")

        vehicle=Vehicle(plate_number,vehicle_type)
        entry_time = datetime.now()

        record_dict = {
            "vehicle": {
                 "plate_number": vehicle.plate_number,
                 "vehicle_type": vehicle.vehicle_type
            },
                 "mall": mall["name"],
                 "entry_time": entry_time.strftime("%Y-%m-%d %H:%M:%S"),
                 "exit_time": None,
                 "duration": None
            }
        self.parking_records.append(record_dict)
        self.dm.save_parking_records(self.parking_records)


    def register_vehicle_exit(self): # records a vehicle leaving
        plate_number=input("Enter plate number: ")

        for record in self.parking_records:
            if record["vehicle"]["plate_number"] == plate_number:
                exit_time= datetime.now()
                duration = exit_time - datetime.strptime(record["entry_time"], "%Y-%m-%d %H:%M:%S")
                record["exit_time"] = exit_time.strftime("%Y-%m-%d %H:%M:%S")
                record["duration"] = str(duration)
       
                self.dm.save_parking_records(self.parking_records)

    def calculate_payment(self,record): # calculates the parking fee
        if record["exit_time"] is None:
            print("Vehicle has not exited yet.")
            return 0
    
        duration = datetime.strptime(record["exit_time"], "%Y-%m-%d %H:%M:%S") - datetime.strptime(record["entry_time"], "%Y-%m-%d %H:%M:%S")
        hours = duration.total_seconds() / 3600
    
        import math
        hours = math.ceil(hours)
    
        mall_name = record["mall"]
    
        if mall_name == "Gateway":
            amount = 15
        elif mall_name == "Pavilion":
            amount = hours * 10
        elif mall_name == "La Lucia":
            amount = min(hours * 12, 60)
        else:
            amount = 0
    
        return amount
    def save_payment(self,record,amount): #stores the payment
        payment = {
        "vehicle": record["vehicle"]["plate_number"],
        "amount_paid": amount,
        "payment_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "mall": record["mall"]
    }
        self.payments.append(payment)
        self.dm.save_payments(self.payments)

    def generate_reports(self): # produces a report
        self.report_generator.generate_mall_report()
        self.report_generator.generate_owner_report()