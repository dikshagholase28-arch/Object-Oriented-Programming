class BankAccount:
    def __init__(self, acc_no, acc_name, balance):
        self.acc_no = acc_no
        self.acc_name = acc_name
        self.balance = balance

    def display(self):
        print(f"Account No={self.acc_no} Account Name={self.acc_name} Balance={self.balance}")

b1 = BankAccount(12345, "Diksha", 50000)
b1.display()

print("----------------------")

b2 = BankAccount(67890, "Sakshi", 30000)
b2.display()