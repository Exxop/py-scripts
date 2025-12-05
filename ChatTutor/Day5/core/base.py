from abc import ABC, abstractmethod

class PaymentProcessor(ABC):
    """Abstract interface for all payment gateways"""

    @abstractmethod
    def process_payment(self, amount: float) -> bool:
        """Process the payment and return True/False based on success."""
        pass

    @abstractmethod
    def refund(self, transaction_id: str) -> bool:
        """Refund a trnsaction by ID."""
        pass

    