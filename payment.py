import time

class Payment:
    def __init__(self, cart):
        self.cart = cart

    def register_payment(self):
        if self.cart.is_empty():
            print("W koszyku nie ma jeszcze żadnych biletów.")
            return

        print(f"Wartość biletów w koszyku: {self.cart.get_value():5.2f} zł.")
        
        while True:
            print("Wybierz metodę płatności:\nc - karta\ng - gotówka\nb - blik\np - powrót\nk - koniec")
            payment_method = input("Twój wybór: ")[0]
            
            if payment_method == "c":
                self.pay_by_card()
                break
            elif payment_method == "b":
                if not self.pay_by_blik():
                    continue  
                break
            elif payment_method == "g":
                self.pay_by_cash()
                break
            elif payment_method == "p":
                return  
            elif payment_method == "k":
                self.end_machine()
                return
            else:
                print("Niepoprawny wybór, spróbuj ponownie.")

        print("Drukowanie biletów ...")
        time.sleep(len(self.cart.tickets))
        print("Dziękujemy za skorzystanie z automatu biletowego. Zapraszamy ponownie!")
        self.cart.clear()
        exit()

    def pay_by_card(self):
        input("Proszę zbliżyć kartę ...")

    def pay_by_cash(self):
        to_pay = self.cart.get_value()
        paid = 0
        while paid < to_pay:
            print(f"Kwota do zapłaty: {(to_pay - paid):5.2f} zł.")
            paid += float(input("Wrzuć pieniądze: "))
            if paid > to_pay:
                print(f"Reszta: {(paid - to_pay):5.2f} zł.")

    def pay_by_blik(self):
        blik = input("Podaj kod BLIK: ")
        if len(blik) != 6 or not blik.isdigit(): 
            print("Płatność nie powiodła się, spróbuj ponownie")
            return False
        return True

    def end_machine(self):
        choice = input("Czy na pewno chcesz porzucić koszyk (t - tak)? ")[0]
        if choice == "t":
            exit()