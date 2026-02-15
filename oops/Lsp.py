from abc import ABC, abstractmethod

class Delivery(ABC):
    @abstractmethod
    def deliver(self, order_id): ...

class SchedulableDelivery(Delivery):
    @abstractmethod
    def schedule(self, order_id, date): ...

class ExpressDelivery(SchedulableDelivery):
    def deliver(self, order_id):
        print(f"Delivering {order_id} via Express")
    def schedule(self, order_id, date):
        print(f"Scheduled {order_id} on {date}")

class DigitalDelivery(Delivery):
    def deliver(self, order_id):
        print(f"Sending download link for {order_id}")

x = ExpressDelivery()
x.deliver("23232")