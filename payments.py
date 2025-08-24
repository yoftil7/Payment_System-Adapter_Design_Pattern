from abc import ABC, abstractmethod


class PaymentProcessor(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class StripePayment(PaymentProcessor):
    def pay(self, amount):
        return f"Processing payment of {amount} using Stripe."


class PayPal:
    def make_payment(self, amount_in_cents):
        return f"Processing payment of {amount_in_cents} using PayPal."


class PayPalAdapter(PaymentProcessor):
    def __init__(self, paypal: PayPal):
        self.paypal = paypal

    def pay(self, amount):
        amount_in_cents = int(amount * 100)
        return self.paypal.make_payment(amount_in_cents)
