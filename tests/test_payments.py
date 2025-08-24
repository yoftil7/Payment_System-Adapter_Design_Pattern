import pytest
from payments import StripePayment, PayPal, PayPalAdapter


def test_stripe_payment(capsys):
    stripe = StripePayment()
    results = stripe.pay(100)
    # captured = capsys.readouterr()
    assert "Stripe" in results


def test_paypal_payment(capsys):
    paypal = PayPal()
    adapter = PayPalAdapter(paypal)
    results = adapter.pay(200)
    # captured = capsys.readouterr()
    assert "PayPal" in results
