
from system import ParkingSystem
system= ParkingSystem()
while True:

    print("Welcome to the Parking System")
    print("\n1. Register")
    print("2. Login")
    print("3. Exit")
    
    choice=input("Enter your choice: ")

    if choice =="1":
        system.register_user()

    elif choice =="2":
        user = system.login_user()
        if user is not None:
            if user["role"]== "customer":
                system.customer_menu(user)
            elif user["role"]=="admin":
                system.admin_menu(user)
            elif user["role"] == "owner":
                system.owner_menu(user)
       

    elif choice =="3":
        print("Goodbye :>")
        break

 
