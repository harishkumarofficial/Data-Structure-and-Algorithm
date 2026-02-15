"""
An abstract class is like a blueprint for other classes.
It defines what methods must exist, but not how they work.
Child classes must fill in the details.
You can’t create objects of an abstract class directly.
"""

from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod   # Defining the abstract classes
    def pay(self, amount):
        ...

class GPay(Payment):
    def pay(self, amount):
        print(f"paid amount: {amount} using Gpay")

class PhonePay(Payment):
    def pay(self, amount, upi):
        print(f"paid amount: {amount} using the Phone Pay from this upi  upi_{upi}")

gpay = GPay()
gpay.pay(1)

phonepay = PhonePay()
phonepay.pay("11", 99)


