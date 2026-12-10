Categories = ("Electronics", "Food", "Furniture")


class Product:

    def __init__(self ,name,price,quantity,category):
        self.__name = name
        self.__price = price
        self.__quantity = quantity
        self.__category = category


    @property
    def name(self) :
        return self.__name

    @property
    def price(self) :
        return self.__price

    @property
    def quantity(self) :
        return self.__quantity

    @property
    def category(self) :
        return self.__category

    @name.setter
    def name(self,name):
        if name!="":
            self.__name=name

    @price.setter
    def price(self, price):
        if price >0:
            self.__price = price

    @quantity.setter
    def quantity(self, quantity):
        if quantity > 0:
            self.__quantity= quantity

    @category.setter
    def category(self, category):
        if category in Categories:
            self.__category=category

    def increase_stock(self,amount):
        if amount>0:
            self.__quantity+=amount

    def decrease_stock(self,amount):
        if amount>0 and self.__quantity>=amount:
            self.__quantity-=amount

    def calculate_total_value(self):
        return f"Total value: {self.__quantity*self.__price}"

    def __str__(self):
        return f"Name: {self.__name}, Price: {self.__price}, Quantity: {self.__quantity}"

    def __eq__(self,other):
        return self.name == other.name and self.category == other.category

    def __lt__(self,other):
        return self.price < other.price

    def __add__(self,other):
        self.__quantity+=other.quantity
        return self
    def __mul__(self,n):
        self.__quantity*=n
        return self



product1 = Product(
        "Keyboard",
        1500,
        10,
        "Electronics")

product2 = Product(
        "Keyboard",
        1500,
        5,
        "Electronics")  # Порівняння
print(product1 == product2)  # Порівняння за ціною
print(product1 < product2)  # Об'єднання кількості
result = product1 + product2  # Множення кількості
print(result)
result = product1 * 3
print(result)
product1.quantity = 5
print(product1)