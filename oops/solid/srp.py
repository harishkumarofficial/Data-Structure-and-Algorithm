# A class should have only one reason to change.

from abc import ABC, abstractmethod

# Abstract base
class OrderProcessor(ABC):
    @abstractmethod
    def process(self, order):
        pass

# Concrete implementations
class StandardProcessor(OrderProcessor):
    def process(self, order):
        print("Processing Standard Order")

class ExpressProcessor(OrderProcessor):
    def process(self, order):
        print("Processing Express Order")

class VipProcessor(OrderProcessor):
    def process(self, order):
        print("Processing VIP Order")

# Factory or DI container picks the right processor
def get_processor(order_type: str) -> OrderProcessor:
    processors = {
        "STD": StandardProcessor(),
        "EXP": ExpressProcessor(),
        "VIP": VipProcessor()
    }
    return processors[order_type]
