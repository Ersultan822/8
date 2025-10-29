from abc import ABC, abstractmethod

class IPaymentProcessor(ABC):
    @abstractmethod
    def process_payment(self, amount: float):
        pass

class PayPalPaymentProcessor(IPaymentProcessor):
    def process_payment(self, amount: float):
        print(f"Processing PayPal payment of ${amount:.2f}")

class StripePaymentService:
    def make_transaction(self, total_amount: float):
        print(f"Processing Stripe transaction of ${total_amount:.2f}")

class StripePaymentAdapter(IPaymentProcessor):
    def __init__(self, stripe_service: StripePaymentService):
        self._stripe_service = stripe_service
    def process_payment(self, amount: float):
        self._stripe_service.make_transaction(amount)

class QiwiPaymentService:
    def send_payment(self, sum_to_pay: float):
        print(f"Processing Qiwi payment of ${sum_to_pay:.2f}")

class QiwiPaymentAdapter(IPaymentProcessor):
    def __init__(self, qiwi_service: QiwiPaymentService):
        self._qiwi_service = qiwi_service
    def process_payment(self, amount: float):
        self._qiwi_service.send_payment(amount)

if __name__ == "__main__":
    paypal = PayPalPaymentProcessor()
    stripe = StripePaymentAdapter(StripePaymentService())
    qiwi = QiwiPaymentAdapter(QiwiPaymentService())
    for processor in [paypal, stripe, qiwi]:
        processor.process_payment(50.0)
