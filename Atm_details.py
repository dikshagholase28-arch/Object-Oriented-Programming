class ATM:
    def __init__(self, atm_id, location, cash):
        self.atm_id = atm_id
        self.location = location
        self.cash = cash

    def display(self):
        print(f"ATM ID={self.atm_id} Location={self.location} Cash={self.cash}")

a1 = ATM(101, "Pune", 50000)
a1.display()

print("----------------------")

a2 = ATM(102, "Kolhapur", 30000)
a2.display()