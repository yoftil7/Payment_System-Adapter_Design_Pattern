from payments import StripePayment, PayPal, PayPalAdapter


def main():
    # Using Stripe (directly compatible)
    stripe_processor = StripePayment()
    print(stripe_processor.pay(50.0))

    # Using PayPal (needs adapter)
    paypal = PayPal()
    paypal_adapter = PayPalAdapter(paypal)
    print(paypal_adapter.pay(75.0))

    if __name__ == "__main__":
        main()
