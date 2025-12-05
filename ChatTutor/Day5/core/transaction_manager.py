# core/transaction_manager.py
from datetime import datetime
import uuid
import json
import os

class TransactionManager:
    """Handles all payments and persists records to a JSON file."""

    def __init__(self, payment_gateway):
        # Composition: TransactionManager HAS-A PaymentProcessor
        self._gateway = payment_gateway
        self._transactions = []
        self._data_file = f"{type(payment_gateway).__name__}_transactions.json"

        # Load past transactions if available
        self._load_transactions()


    # 🧾-------------------- CORE PAYMENT METHODS --------------------
    def make_payment(self, amount: float):
        """Initiate a payment through the connected gateway."""
        print("\n=== Initiating Payment ===")
        transaction_id = str(uuid.uuid4())

        try:
            success = self._gateway.process_payment(amount)
            status = "success" if success else "failed"

            record = {
                "id": transaction_id,
                "amount": amount,
                "gateway": type(self._gateway).__name__,
                "timestamp": datetime.utcnow().isoformat(),
                "status": status,
            }

            self._transactions.append(record)
            self._save_transactions()  # persist update
            print(f"Transaction {transaction_id[:8]} → {status.upper()}")

        except Exception as e:
            print(f"⚠️ Payment error: {e}")

    def issue_refund(self, transaction_id: str):
        """Initiate a refund through the same gateway."""
        print("\n=== Initiating Refund ===")
        found = next((t for t in self._transactions if t["id"] == transaction_id), None)
        if not found:
            print("Transaction not found.")
            return False

        if found["status"] != "success":
            print("Cannot refund an unsuccessful transaction.")
            return False

        success = self._gateway.refund(transaction_id)
        if success:
            found["status"] = "refunded"
            self._save_transactions()  # persist update
            print(f"✅ Refund completed for {transaction_id[:8]}")
        return success

    def transaction_history(self):
        """Display all transactions in a formatted way."""
        print("\n=== 🧾 Transaction History ===")
        if not self._transactions:
            print("No transactions yet.")
            return

        for t in self._transactions:
            print(
                f"[{t['timestamp']}] {t['gateway']}: ${t['amount']} → {t['status'].upper()} (ID: {t['id'][:8]})"
            )

    # 💾-------------------- FILE HANDLING METHODS --------------------
    def _save_transactions(self):
        """Save all transactions to JSON file."""
        try:
            with open(self._data_file, "w") as f:
                json.dump(self._transactions, f, indent=4)
            print(f"💾 Transactions saved to {self._data_file}")
        except Exception as e:
            print(f"⚠️ Error saving transactions: {e}")

    def _load_transactions(self):
        """Load existing transactions from JSON file."""
        if os.path.exists(self._data_file):
            try:
                with open(self._data_file, "r") as f:
                    self._transactions = json.load(f)
                print(f"📂 Loaded {len(self._transactions)} past transactions from {self._data_file}")
            except Exception as e:
                print(f"⚠️ Error loading transactions: {e}")
