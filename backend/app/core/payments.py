def initiate_payment(amount):
    return {
        "payment_url": f"https://checkout.flutterwave.com/pay/demo{amount}",
        "reference": f"ASHIRU_{amount}"
    }
