from models.user import User

class Customer(User):
    def __init__(self, username, password, role):
        super().__init__(username, password, role)