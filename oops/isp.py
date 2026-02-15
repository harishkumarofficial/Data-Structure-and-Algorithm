from abc import ABC, abstractmethod

class Delivery(ABC):
    @abstractmethod
    def deliver(self, order_id): ...

class Schedulable(ABC):
    @abstractmethod
    def schedule_delivery(self, order_id, date): ...

class Trackable(ABC):
    @abstractmethod
    def track_delivery(self, order_id): ...

class Cancelable(ABC):
    @abstractmethod
    def cancel_delivery(self, order_id): ...

class ExpressDelivery(Delivery, Schedulable, Trackable, Cancelable):
    def deliver(self, order_id): print("Express delivery started")
    def schedule_delivery(self, order_id, date): print("Scheduled Express")
    def track_delivery(self, order_id): print("Tracking Express")
    def cancel_delivery(self, order_id): print("Cancelled Express")

class DigitalDelivery(Delivery):
    def deliver(self, order_id): print("Download link sent")
    # Not forced to implement schedule, track, or cancel

x = ExpressDelivery()
x.deliver("22")