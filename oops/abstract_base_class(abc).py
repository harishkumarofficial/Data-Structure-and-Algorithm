# from abc import ABC, abstractmethod
#
# class PaymentGateway(ABC):
#     @abstractmethod
#     def pay(self):
#         print("Payment Function Called Successfully")
#
# class Reactivation(PaymentGateway):
#     def paying(self):
#         print("Reactivation successfuly")
#
# value = Reactivation()
# value.pay()


from abc import ABC, abstractmethod
class Delivery(ABC):
    @abstractmethod
    def deliver(self, order_id): ...

# For deliveries that need scheduling
class SchedulableDelivery(Delivery):
    @abstractmethod
    def schedule_delivery(self, order_id, date): ...

# Express Delivery → supports scheduling
class ExpressDelivery(SchedulableDelivery):
    def deliver(self, order_id):
        print(f"Delivering order {order_id} via Express")
    def schedule_delivery(self, order_id, date):
        print(f"Scheduled express delivery for order {order_id} on {date}")

# Digital Delivery → does not support scheduling
class DigitalDelivery(Delivery):
    def deliver(self, order_id):
        print(f"Sending download link for order {order_id}")

x: SchedulableDelivery() = ExpressDelivery()
x.deliver(22)
x.schedule_delivery(1, 22)