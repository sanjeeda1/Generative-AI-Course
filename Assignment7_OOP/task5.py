from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass


class CreditCardPayment(Payment):
    def process_payment(self, amount):
        print('Credit card payment:', amount)


class UPIPayment(Payment):
    def process_payment(self, amount):
        print('UPI payment:', amount)


card = CreditCardPayment()
upi = UPIPayment()
card.process_payment(1000)
upi.process_payment(500)
