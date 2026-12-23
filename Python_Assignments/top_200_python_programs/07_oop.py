"""Programs 121-140: classes, objects, and core OOP patterns."""

from dataclasses import dataclass
from enum import Enum


class Circle:
    def __init__(self, radius):
        if radius < 0:
            raise ValueError("radius must be non-negative")
        self.radius = radius

    def area(self):
        import math
        return math.pi * self.radius ** 2


def circle_area_demo(radius):
    return Circle(radius).area()


class Rectangle:
    def __init__(self, width, height):
        self.width, self.height = width, height

    def area(self):
        return self.width * self.height


def rectangle_demo(width, height):
    return Rectangle(width, height).area()


class Student:
    def __init__(self, name, marks):
        self.name, self.marks = name, list(marks)

    def average(self):
        return sum(self.marks) / len(self.marks) if self.marks else 0


def student_average_demo(name, marks):
    return Student(name, marks).average()


class BankAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("starting balance must be non-negative")
        self.owner, self.balance = owner, balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            raise ValueError("withdrawal must be positive and within the balance")
        self.balance -= amount
        return self.balance


def bank_account_demo(owner, starting_balance, deposit, withdrawal):
    account = BankAccount(owner, starting_balance)
    account.deposit(deposit)
    return account.withdraw(withdrawal)


class Employee:
    def __init__(self, name, annual_salary):
        self.name, self.annual_salary = name, annual_salary

    def monthly_salary(self):
        return self.annual_salary / 12


def employee_demo(name, salary):
    return Employee(name, salary).monthly_salary()


class Book:
    def __init__(self, title, author):
        self.title, self.author = title, author

    def __str__(self):
        return f"{self.title} by {self.author}"


def book_demo(title, author):
    return str(Book(title, author))


class InstanceCounter:
    count = 0

    def __init__(self):
        type(self).count += 1


def instance_counter_demo():
    before = InstanceCounter.count
    InstanceCounter()
    InstanceCounter()
    return InstanceCounter.count - before


class User:
    def __init__(self, name, email):
        self.name, self.email = name, email

    @classmethod
    def from_record(cls, record):
        return cls(record["name"], record["email"])


def classmethod_factory_demo(record):
    user = User.from_record(record)
    return user.name, user.email


class EmailAddress:
    @staticmethod
    def is_valid(value):
        return "@" in value and "." in value.rsplit("@", 1)[-1]


def staticmethod_demo(address):
    return EmailAddress.is_valid(address)


class Animal:
    def speak(self):
        return "some sound"


class Dog(Animal):
    def speak(self):
        return "woof"


def inheritance_demo():
    return Dog().speak()


class SquareShape:
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2


class CircleShape:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        import math
        return math.pi * self.radius ** 2


def polymorphism_demo():
    return [shape.area() for shape in (SquareShape(3), CircleShape(2))]


class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def fahrenheit(self):
        return self.celsius * 9 / 5 + 32


def property_demo(celsius):
    return Temperature(celsius).fahrenheit


class Wallet:
    def __init__(self, balance=0):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def add(self, amount):
        if amount < 0:
            raise ValueError("amount must be non-negative")
        self.__balance += amount


def encapsulation_demo(starting_balance, amount):
    wallet = Wallet(starting_balance)
    wallet.add(amount)
    return wallet.balance


@dataclass
class Point:
    x: float
    y: float

    def distance_from_origin(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5


def dataclass_demo(x, y):
    return Point(x, y).distance_from_origin()


class Priority(Enum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3


def enum_demo(name):
    return Priority[name.upper()].value


class InvalidAgeError(ValueError):
    """Raised when an age is outside the allowed range."""


def validate_age(age):
    if not 0 <= age <= 130:
        raise InvalidAgeError("age must be between 0 and 130")
    return "valid age"


def custom_exception_demo(age):
    try:
        return validate_age(age)
    except InvalidAgeError as error:
        return str(error)


class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


def iterator_demo(start):
    return list(Countdown(start))


class NoteContext:
    def __init__(self):
        self.messages = []

    def __enter__(self):
        self.messages.append("entered")
        return self.messages

    def __exit__(self, exception_type, exception, traceback):
        self.messages.append("exited")
        return False


def context_manager_demo(message):
    context = NoteContext()
    with context as messages:
        messages.append(message)
    return context.messages


@dataclass
class Vector:
    x: float
    y: float

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)


def operator_overloading_demo(first, second):
    return first + second


class Engine:
    def start(self):
        return "engine started"


class Car:
    def __init__(self, model):
        self.model = model
        self.engine = Engine()

    def start(self):
        return f"{self.model}: {self.engine.start()}"


def composition_demo(model):
    return Car(model).start()


EXAMPLES = [
    ("121 Circle class and area", circle_area_demo, (3,)),
    ("122 Rectangle class and area", rectangle_demo, (4, 6)),
    ("123 Student class and average", student_average_demo, ("Ari", [80, 90, 100])),
    ("124 Bank account deposit and withdrawal", bank_account_demo, ("Lee", 100, 50, 30)),
    ("125 Employee monthly salary", employee_demo, ("Morgan", 60000)),
    ("126 Book string representation", book_demo, ("Python Basics", "A. Reader")),
    ("127 Class variable instance counter", instance_counter_demo, ()),
    ("128 Class method factory", classmethod_factory_demo, ({"name": "Sam", "email": "sam@example.com"},)),
    ("129 Static method validation", staticmethod_demo, ("learner@example.com",)),
    ("130 Inheritance and method override", inheritance_demo, ()),
    ("131 Polymorphic area methods", polymorphism_demo, ()),
    ("132 Property for Fahrenheit", property_demo, (20,)),
    ("133 Encapsulated wallet balance", encapsulation_demo, (25, 10)),
    ("134 Dataclass point", dataclass_demo, (3, 4)),
    ("135 Enum lookup", enum_demo, ("high",)),
    ("136 Custom exception", custom_exception_demo, (150,)),
    ("137 Iterable countdown", iterator_demo, (5,)),
    ("138 Context manager lifecycle", context_manager_demo, ("inside context",)),
    ("139 Operator overloading for vectors", operator_overloading_demo, (Vector(1, 2), Vector(3, 4))),
    ("140 Composition with Car and Engine", composition_demo, ("Roadster",)),
]


if __name__ == "__main__":
    for title, function, args in EXAMPLES:
        print(f"{title} | input={args!r} | output={function(*args)!r}")
