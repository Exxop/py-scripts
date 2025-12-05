# main.py
from core.gateways import PayPalGateway, StripeGateway, CryptoWalletGateway
from core.transaction_manager import TransactionManager


def main():
    print("=== 💳 Payment Processing Simulation ===")

    # 1️⃣ Create payment gateways (abstraction in action)
    paypal = PayPalGateway("user@example.com")
    stripe = StripeGateway("sk_live_1234567890")
    crypto = CryptoWalletGateway("0xAF67b19D9F2e87A")

    # 2️⃣ Create transaction managers (composition)
    paypal_manager = TransactionManager(paypal)
    stripe_manager = TransactionManager(stripe)
    crypto_manager = TransactionManager(crypto)

    # 3️⃣ Perform some payments
    paypal_manager.make_payment(250)
    paypal_manager.make_payment(1500)

    stripe_manager.make_payment(9000)
    stripe_manager.make_payment(15000)   # exceeds limit — should fail

    crypto_manager.make_payment(120)
    crypto_manager.make_payment(350)

    # 4️⃣ View all transaction histories
    paypal_manager.transaction_history()
    stripe_manager.transaction_history()
    crypto_manager.transaction_history()

    # 5️⃣ Try a refund on PayPal
    if paypal_manager._transactions:   # pick the first one
        first_tx = paypal_manager._transactions[0]["id"]
        paypal_manager.issue_refund(first_tx)

        paypal_manager.transaction_history()


if __name__ == "__main__":
    main()
