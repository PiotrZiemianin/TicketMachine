class Ticket:
    def __init__(self, discount, ticket_type, validity, price):
        self.discount = discount
        self.type = ticket_type
        self.validity = validity
        self.price = price

    def __str__(self):
        return f"Bilet {self.discount} {self.type} {self.validity}"