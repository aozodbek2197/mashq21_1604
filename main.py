# 1-mashq
from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, name):
        self.name = name
    @abstractmethod
    def make_sound(self): pass
    @abstractmethod
    def move(self): pass

class Mammal(Animal):
    def make_sound(self): print(f"{self.name} 'Vov-vov!' deb ovoz chiqardi.")
    def move(self): print(f"{self.name} yugurib ketdi.")

class Bird(Animal):
    def make_sound(self): print(f"{self.name} 'Chir-chir!' deb sayradi.")
    def move(self): print(f"{self.name} uchib ketdi.")

class Reptile(Animal):
    def make_sound(self): print(f"{self.name} 'Sh-sh-sh!' deb ovoz chiqardi.")
    def move(self): print(f"{self.name} sudralib ketdi.")

class Zoo:
    def __init__(self):
        self.animals = []
    def add_animal(self, animal):
        self.animals.append(animal)
    def make_all_sounds(self):
        for a in self.animals: a.make_sound()

zoo = Zoo()
zoo.add_animal(Mammal("Sher"))
zoo.add_animal(Bird("Qaldirg'och"))
zoo.make_all_sounds()
# 2-mashq
from abc import ABC, abstractmethod
import math

class Shape(ABC):
    def __init__(self, name): self.name = name
    @abstractmethod
    def area(self): pass
    @abstractmethod
    def perimeter(self): pass
    def info(self):
        print(f"{self.name}: Maydon={self.area():.2f}, Perimetr={self.perimeter():.2f}")

class Circle(Shape):
    def __init__(self, r):
        super().__init__("Doira")
        self.r = r
    def area(self): return math.pi * self.r**2
    def perimeter(self): return 2 * math.pi * self.r

class Rectangle(Shape):
    def __init__(self, w, h):
        super().__init__("To'rtburchak")
        self.w, self.h = w, h
    def area(self): return self.w * self.h
    def perimeter(self): return 2 * (self.w + self.h)

shapes = [Circle(5), Rectangle(4, 6)]
for s in shapes: s.info()
# 3-mashq
from abc import ABC, abstractmethod

class Account(ABC):
    def __init__(self, num, bal=0):
        self._num = num
        self._bal = bal
    def deposit(self, amt):
        if amt > 0: self._bal += amt
    def get_balance(self): return self._bal
    @abstractmethod
    def withdraw(self, amt): pass

class SavingsAccount(Account):
    def __init__(self, num, bal=0, rate=0.05):
        super().__init__(num, bal)
        self.rate = rate
    def withdraw(self, amt):
        if amt <= self.get_balance():
            self.deposit(-amt)
            print("Yechib olindi")
    def add_interest(self):
        self.deposit(self.get_balance() * self.rate)

sa = SavingsAccount("SA001", 1000)
sa.deposit(500)
sa.withdraw(300)
sa.add_interest()
# 4-mashq
class Vehicle:
    def __init__(self, brand, fuel=100):
        self.brand = brand
        self.fuel = fuel
    def drive(self, dist):
        need = dist / 10
        if self.fuel >= need:
            self.fuel -= need
            print(f"{self.brand} {dist}km yurdi. Yoqilg'i: {self.fuel:.1f}")

class ElectricCar(Vehicle):
    def __init__(self, brand):
        super().__init__(brand)
        self.battery = 100
    def drive(self, dist):
        need = dist / 5
        if self.battery >= need:
            self.battery -= need
            print(f"{self.brand} (EV) {dist}km yurdi. Batareya: {self.battery:.1f}%")

vehicles = [Vehicle("BMW"), ElectricCar("Tesla")]
for v in vehicles: v.drive(30)
# 5-mashq
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.base = salary
    def get_salary(self): return self.base

class Manager(Employee):
    def __init__(self, name, salary, bonus=5000):
        super().__init__(name, salary)
        self.bonus = bonus
        self.team = []
    def add_employee(self, emp):
        self.team.append(emp)
    def get_salary(self):
        return self.base + self.bonus + len(self.team)*1000

class Developer(Employee):
    def get_salary(self): return self.base * 1.2

mgr = Manager("Ali", 15000)
mgr.add_employee(Developer("Vali", 8000))
print("Manager maoshi:", mgr.get_salary())
