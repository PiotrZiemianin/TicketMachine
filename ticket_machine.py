from cart import Cart
from prices import Prices
from payment import Payment
from menu import Menu

class TicketMachine:
    def __init__(self):
        self.prices = Prices()
        self.cart = Cart()
        self.menu = Menu(self.cart, self.prices)
        self.payment = Payment(self.cart)

    def end_machine(self):
        choice = input("Czy na pewno chcesz porzucić koszyk (t - tak)? ")[0]
        if choice == "t":
            exit()

    def run(self):
        while True:
            print("\nWybierz jedną z opcji:\n1 – dodaj bilet\n2 – pokaż koszyk\n3 – zapłać\n4 – zakończ program")
            option = input("Twój wybór: ")[0]

            if option == "1":
                self.menu.add_ticket()
            elif option == "2":
                self.cart.display()
            elif option == "3":
                self.payment.register_payment()
            elif option == "4":
                self.end_machine()
            else:
                print("Niepoprawny wybór, spróbuj ponownie.")

if __name__ == "__main__":
    machine = TicketMachine()
    machine.run()
    main()