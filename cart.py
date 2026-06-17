class Cart:
    def __init__(self):
        self.tickets = []

    def add_ticket(self, ticket):
        self.tickets.append(ticket)

    def is_empty(self):
        return len(self.tickets) == 0

    def get_value(self):
        return sum(ticket.price for ticket in self.tickets)

    def clear(self):
        self.tickets.clear()

    def display(self):
        if self.is_empty():
            print("W koszyku nie ma jeszcze żadnych biletów.")
        else:
            print("Zawartość koszyka\n")
            print("Lp. |    Cena    | Bilet")
            for index, ticket in enumerate(self.tickets):
                print(f"{index+1:3} | {ticket.price:7.2f} zł | {ticket}")
            print(f"\nWartość biletów w koszyku: {self.get_value():5.2f} zł.")