from abc import ABC, abstractmethod

class Beverage(ABC):
    @abstractmethod
    def get_description(self):
        pass

    @abstractmethod
    def cost(self):
        pass

class Espresso(Beverage):
    def get_description(self):
        return "Espresso"
    def cost(self):
        return 5.0

class Tea(Beverage):
    def get_description(self):
        return "Tea"
    def cost(self):
        return 3.0

class Latte(Beverage):
    def get_description(self):
        return "Latte"
    def cost(self):
        return 6.0

class Mocha(Beverage):
    def get_description(self):
        return "Mocha"
    def cost(self):
        return 6.5

class BeverageDecorator(Beverage):
    def __init__(self, beverage: Beverage):
        self._beverage = beverage
    @abstractmethod
    def get_description(self):
        pass

class Milk(BeverageDecorator):
    def get_description(self):
        return self._beverage.get_description() + ", Milk"
    def cost(self):
        return self._beverage.cost() + 1.0

class Sugar(BeverageDecorator):
    def get_description(self):
        return self._beverage.get_description() + ", Sugar"
    def cost(self):
        return self._beverage.cost() + 0.5

class WhippedCream(BeverageDecorator):
    def get_description(self):
        return self._beverage.get_description() + ", Whipped Cream"
    def cost(self):
        return self._beverage.cost() + 1.5

class Caramel(BeverageDecorator):
    def get_description(self):
        return self._beverage.get_description() + ", Caramel"
    def cost(self):
        return self._beverage.cost() + 1.2

class Chocolate(BeverageDecorator):
    def get_description(self):
        return self._beverage.get_description() + ", Chocolate"
    def cost(self):
        return self._beverage.cost() + 1.3

if __name__ == "__main__":
    beverage = Espresso()
    beverage = Milk(beverage)
    beverage = Sugar(beverage)
    beverage = WhippedCream(beverage)
    print("Your order:", beverage.get_description())
    print("Total cost:", beverage.cost())

    beverage2 = Latte()
    beverage2 = Caramel(beverage2)
    beverage2 = Chocolate(beverage2)
    beverage2 = Sugar(beverage2)
    print("\nYour order:", beverage2.get_description())
    print("Total cost:", beverage2.cost())
