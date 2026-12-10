
from abc import ABC, abstractmethod




class Payment(ABC):

    @abstractmethod
    def get_amount(self):
        pass

    @abstractmethod
    def get_description(self):
        pass

    @abstractmethod
    def process(self):
        pass




class BasicPayment(Payment):

    def __init__(self, amount):
        self.amount = amount

    def get_amount(self):
        return self.amount

    def get_description(self):
        return f"Basic payment: {self.amount:.2f} UAH"

    def process(self):
        print(f"Processing payment: {self.get_amount():.2f} UAH")




class PaymentDecorator(Payment):

    def __init__(self, payment):
        self.payment = payment

    def get_amount(self):
        return self.payment.get_amount()

    def get_description(self):
        return self.payment.get_description()

    def process(self):
        return self.payment.process()


class CommissionDecorator(PaymentDecorator):

    def get_amount(self):
        return self.payment.get_amount() * 1.02

    def get_description(self):
        return self.payment.get_description() + " + Commission (2%)"



class TaxDecorator(PaymentDecorator):

    def get_amount(self):
        return self.payment.get_amount() * 1.05

    def get_description(self):
        return self.payment.get_description() + " + Tax (5%)"



class InsuranceDecorator(PaymentDecorator):

    def get_amount(self):
        return self.payment.get_amount() + 50

    def get_description(self):
        return self.payment.get_description() + " + Insurance (50 UAH)"


# Логування

class LoggingDecorator(PaymentDecorator):

    def process(self):
        print("[LOG] Payment processing started")

        self.payment.process()

        print("[LOG] Payment processing completed")



class NotificationDecorator(PaymentDecorator):

    def process(self):
        self.payment.process()

        print("[NOTIFICATION] Payment successfully processed!")




print("=" * 50)
print("PAYMENT SYSTEM")
print("=" * 50)

payment = BasicPayment(1000)

payment = CommissionDecorator(payment)
payment = TaxDecorator(payment)
payment = InsuranceDecorator(payment)
payment = LoggingDecorator(payment)
payment = NotificationDecorator(payment)


print("\nPayment description:")
print(payment.get_description())

print("\nFinal amount:")
print(f"{payment.get_amount():.2f} UAH")

print("\nProcessing:")
payment.process()




print("\n" + "=" * 50)
print("ORDER COMPARISON")
print("=" * 50)



payment1 = BasicPayment(1000)
payment1 = CommissionDecorator(payment1)
payment1 = TaxDecorator(payment1)
payment1 = InsuranceDecorator(payment1)

print("\nOrder 1: Commission -> Tax -> Insurance")
print(f"Final amount: {payment1.get_amount():.2f} UAH")



payment2 = BasicPayment(1000)
payment2 = InsuranceDecorator(payment2)
payment2 = TaxDecorator(payment2)
payment2 = CommissionDecorator(payment2)

print("\nOrder 2: Insurance -> Tax -> Commission")
print(f"Final amount: {payment2.get_amount():.2f} UAH")



payment3 = BasicPayment(1000)
payment3 = TaxDecorator(payment3)
payment3 = InsuranceDecorator(payment3)
payment3 = CommissionDecorator(payment3)

print("\nOrder 3: Tax -> Insurance -> Commission")
print(f"Final amount: {payment3.get_amount():.2f} UAH")
