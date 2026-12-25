class ShopBilling:
    def __init__(self, customer_name, item_name, bill_amount):
        self.customer_name = customer_name
        self.item_name = item_name
        self.bill_amount = bill_amount

    def display(self):
        print(f"Customer Name={self.customer_name} Item Name={self.item_name} Bill Amount={self.bill_amount}")

s1 = ShopBilling("Diksha", "Laptop", 50000)
s1.display()

print("----------------------")

s2 = ShopBilling("Sakshi", "Mobile", 15000)
s2.display()