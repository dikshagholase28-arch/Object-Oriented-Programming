class BusTicket:
    def __init__(self, ticket_no, passenger_name, ticket_price):
        self.ticket_no = ticket_no
        self.passenger_name = passenger_name
        self.ticket_price = ticket_price

    def display(self):
        print(f"Ticket No={self.ticket_no} Passenger Name={self.passenger_name} Ticket Price={self.ticket_price}")

b1 = BusTicket(101, "Diksha", 500)
b1.display()

print("----------------------")

b2 = BusTicket(102, "Sakshi", 600)
b2.display()