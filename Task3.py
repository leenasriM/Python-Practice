
#Question 3: Online Shopping Payment System
#Concepts: Abstraction + Inheritance + Polymorphism

#Create an abstract class Payment with:
#Abstract method process_payment (amount).
#Concrete method display_message() that prints "Payment Processing Started".

#Create three child classes:
#1. UPI
 #Apply a 2% transaction charge.
#2. CreditCard
 #Apply a 5% transaction charge.
#3. NetBanking
#No transaction charge.

#Requirements:
#1. Each child class must implement process_payment().
#2. Create objects for all payment methods.
#3. Call the same method using different objects.
#4. Display the final payment amount.

from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass
    def display_message(self):
        print("Payment Processing Started")

class UPI(Payment):
    def process_payment(self, amount):
        total_amount = amount + (amount * 2 / 100)
        return total_amount

class CreditCard(Payment):
    def process_payment(self, amount):
        total_amount = amount + (amount * 5 / 100)
        return total_amount

class NetBanking(Payment):
    def process_payment(self, amount):
        total_amount = amount
        return total_amount

upi = UPI()
card = CreditCard()
net = NetBanking()

upi.display_message()
print("UPI Final Amount:", upi.process_payment(1000))

card.display_message()
print("Credit Card Final Amount:", card.process_payment(1000))

net.display_message()
print("Net Banking Final Amount:", net.process_payment(1000))
