from abc import ABC, abstractmethod

class AbstractExample(ABC):
    def non_abstract(self):
        print("Non-abstract method")
    @abstractmethod
    def abstract_method(self):
        pass

class Child(AbstractExample):
    def abstract_method(self):
        print("Implemented abstract method")

c = Child()
c.abstract_method()
c.non_abstract()
