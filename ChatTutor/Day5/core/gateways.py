from core.base import PaymentProcessor
import uuid
import random

class PayPalGateway(PaymentProcessor):
    """Simulate Paypal payment gateway"""

    def __init__(self, account_email: str):
        self.account_email = account_email


    def process_payment(self, amount: float) -> bool:
        if amount <= 0:
            raise ValueError("Amount must be greater than 0.")
        print(f"[Paypay] Processing payment of ${amount} for {self.account_email}")
        success = random.choice([True, True, False])  # simulate success rate
        return success

    
    def refund(self, transaction_id: str) ->  bool:
        print(f"[PayPal] Refunding transaction {transaction_id}")
        return True



class StripeGateway(PaymentProcessor):
    """Simulates Stripe payment gateway."""

    def __init__(self, api_key: str):
        self.api_key = api_key

    
    def process_payment(self, amount: float) -> bool:
        if amount > 10000:
            print("[Stripe] Payment exceeds limit!")
            return False
        print(f"[Stripe] Processing payment of ${amount} using API key {self.api_key[:6]}***")
        return True

    def refund(self, transaction_id: str) -> bool:
        print(f"[Stripe] Refunding transaction {transaction_id}")
        return True




class CryptoWalletGateway(PaymentProcessor):
    """Simulates a cryptocurrency payment gateway."""

    def __init__(self, wallet_address: str):
        self.wallet_address = wallet_address

    def process_payment(self, amount: float) -> bool:
        print(f"[Crypto] Transferring {amount} USDT from wallet {self.wallet_address[:6]}***")
        return True

    def refund(self, transaction_id: str) -> bool:
        print(f"[Crypto] Reversing blockchain transaction {transaction_id}")
        return True