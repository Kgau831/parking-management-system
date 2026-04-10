
import json

'''Take ur DataManager as your librarian,
 you ask for a book= ' load_user()' and
 you giving the book back= 'save_user()'
'''

class DataManager:
    def __init__(self):
        self.users_file= "data/users.json"
        self.malls_file= "data/malls.json"
        self.parking_records_file= "data/parking_records.json"
        self.payments_file= "data/payments.json"

    def load_users(self):
        try:
            with open(self.users_file,"r") as file:
                data=json.load(file)
                return data
        except:
            return[]
    
    def save_users(self,users):
        with open(self.users_file, "w") as file:
            json.dump(users,file)

    
    def load_malls(self):
        try:
            with open(self.malls_file,"r") as file:
                 data=json.load(file)
                 return data
        except:
            return []
        
    def save_malls(self,malls):
        with open(self.malls_file,"w") as file:
            json.dump(malls,file)

    def load_parking_records(self):
        try:
            with open(self.parking_records_file,"r") as file:
                data=json.load(file)
                return data
        except:
            return[]   

    def save_parking_records(self,parking_records):
        with open(self.parking_records_file,"w") as file:
            json.dump(parking_records,file)


    def load_payments(self):
        try:
            with open(self.payments_file,"r") as file:
                data=json.load(file)
                return data
        except:
            return []
        
    def save_payments(self,payments):
        with open(self.payments_file,"w") as file:
            json.dump(payments,file)


''' the reason why we use json files as stated that i imported it,
 it means that any data recorded is permanently stored ,
even if the program shut down, there will be able to access the data. 

Take it as an autosaver in ur laptop, that when the laptop just decides to switch off,
the data stored must not dissappear.

For this instance, a parking system that tracks all the activities occurs, then if loadshedding happens,
the data stored wont dissappear but automatically stored in the 

'''