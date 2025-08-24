## Payment System – Adapter Design Pattern

This project demonstrates the Adapter Design Pattern in Python by building a simple payment system.

The Adapter pattern allows classes with incompatible interfaces to work together. In this example:

StripePayment natively implements the PaymentProcessor interface.

PayPal has an incompatible method (make_payment), so we wrap it in a PayPalAdapter to make it compatible.

## Project Structure

payment_adapter/
│── payments.py # PaymentProcessor, StripePayment, PayPal, PayPalAdapter
│── app.py # Client code using the payment processors
│── tests/
│ └── test_payments.py # Unit tests with pytest

# How It Works

PaymentProcessor (Interface)
Defines a common interface (pay(amount)) for all payment processors.

StripePayment (Concrete Class)
Implements PaymentProcessor directly.

PayPal (Incompatible Class)
Has a different method signature (make_payment(amount_in_cents)).

PayPalAdapter (Adapter Class)
Wraps PayPal and converts the interface to match PaymentProcessor.

Client Code (app.py)
Can now use both Stripe and PayPal interchangeably.

# Usage

Run the app: python3 app.py

Example output:
Processing payment of 50.0 using Stripe.
Processing payment of 7500 using PayPal.

# Running Tests

Run all unit tests with pytest: pytest -v

Expected output:
tests/test_payments.py::test_stripe_payment PASSED
tests/test_payments.py::test_paypal_payment PASSED

# Key Learning

The Adapter Pattern is used to make incompatible interfaces work together.

In real-world systems, this is common when integrating third-party APIs.

Unit tests return strings instead of relying on print statements, making them more reliable.
