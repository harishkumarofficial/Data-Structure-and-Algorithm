class Payment:

    def pay(self, amount):
        print(f"making payment {amount}")

class Gpay(Payment):
    def pay(self, amount):
        print(f"Payment done using the gpay {amount}")

class PhonePay(Payment):
    def pay(self, amount):
        print(f"payment done using the PhonePay {amount}")

def checkout(gatway: Payment, amount):
    gatway.pay(amount)


checkout(gatway=Gpay(), amount=4000)
checkout(gatway=Gpcvay(), amount=4000)