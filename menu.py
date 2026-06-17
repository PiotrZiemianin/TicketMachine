from ticket import Ticket

class Menu:
    PROMPT = "Twój wybór: "
    ERROR_MSG = "Niepoprawny wybór, spróbuj ponownie."

    def __init__(self, cart, prices):
        self.cart = cart
        self.prices = prices

    def add_ticket(self):
        discount = self.choose_discount()
        if not discount: return

        ticket_type, validity = self.choose_type()
        if not ticket_type or not validity: return

        price = self.prices.get_price(discount, ticket_type, validity)
        ticket = Ticket(discount, ticket_type, validity, price)
        
        self.cart.add_ticket(ticket)
        print(f"Dodano do koszyka {ticket} za cenę {price} zł")

    def choose_discount(self):
        while True:
            print("Wybierz typ biletu:\nn – normalny\nu – ulgowy\np - powrót\nk - koniec")
            ch = input(self.PROMPT)[0]
            if ch == "n": return "normalny"
            elif ch == "u": return "ulgowy"
            elif ch == "p": return None
            elif ch == "k": self.end_machine(); return None
            else: print(self.ERROR_MSG)

    def choose_validity_from_map(self, prompt_text, options_map):
        while True:
            print(prompt_text)
            ch = input(self.PROMPT)[0]
            if ch in options_map: return options_map[ch]
            elif ch == "p": return None
            elif ch == "k": self.end_machine(); return None
            else: print(self.ERROR_MSG)

    def choose_type(self):
        while True:
            print("Wybierz rodzaj biletu:\no – okresowy\nc – czasowy\nj – jednorazowy\np - powrót\nk - koniec")
            ch = input(self.PROMPT)[0]

            if ch == "o":
                val = self.choose_validity_from_map(
                    "Wybierz okres ważnosci biletu:\n1 – półroczny\n2 – miesięczny\n3 – tygodniowy\n4 – jednodniowy\np - powrót\nk - koniec",
                    {"1": "półroczny", "2": "miesięczny", "3": "tygodniowy", "4": "jednodniowy"}
                )
                return ("okresowy", val) if val else (None, None)

            elif ch == "c":
                val = self.choose_validity_from_map(
                    "Wybierz okres ważnosci biletu:\n1 – 60 minut\n2 – 30 minut\n3 – 10 minut\np - powrót\nk - koniec",
                    {"1": "60 - minutowy", "2": "30 - minutowy", "3": "10 - minutowy"}
                )
                return ("czasowy", val) if val else (None, None)

            elif ch == "j":
                val = self.choose_validity_from_map(
                    "Wybierz obszar ważnosci biletu:\n1 – miejski\n2 – aglomeracyjny\np - powrót\nk - koniec",
                    {"1": "miejski", "2": "aglomeracyjny"}
                )
                return ("jednorazowy", val) if val else (None, None)

            elif ch == "p": return None, None
            elif ch == "k": self.end_machine(); return None, None
            else: print(self.ERROR_MSG)

    def end_machine(self):
        choice = input("Czy na pewno chcesz porzucić koszyk (t - tak)? ")[0]
        if choice == "t":
            exit()