# Задача 1 
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        print("Транспорт запущен")


class Bike(Vehicle):
    def __init__(self, brand, speed):
        super().__init__(brand)
        self.speed = speed

    def info(self):
        print(f"Бренд: {self.brand}, Скорость: {self.speed}")


bike = Bike("Yamaha", 120)
bike.start()
bike.info()


# Задача 2 
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def total_salary(self):
        return self.salary + self.bonus


manager = Manager("Alex", 5000, 1500)
print("Общая зарплата:", manager.total_salary())


# Задача 3 
class Camera:
    def photo(self):
        print("Фото сделано")


class Phone:
    def call(self):
        print("Идет звонок")


class SmartPhone(Camera, Phone):
    def info(self):
        print("Я смартфон")


phone = SmartPhone()
phone.info()
phone.photo()
phone.call()


# Задача 4 
class Product:
    def __init__(self, price):
        self.__price = price

    def get_price(self):
        return self.__price

    def set_price(self, price):
        if price >= 1:
            self.__price = price
        else:
            print("Цена должна быть не меньше 1")


product = Product(100)
print(product.get_price())
product.set_price(50)
print(product.get_price())
product.set_price(0)


# Задача 5 
class Account:
    def __init__(self, balance=0):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("Нельзя внести отрицательную сумму")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Недостаточно средств")
        elif amount <= 0:
            print("Сумма должна быть больше 0")
        else:
            self.__balance -= amount

    def get_balance(self):
        return self.__balance


acc = Account(100)
acc.deposit(50)
acc.withdraw(30)
acc.withdraw(200)
print("Баланс:", acc.get_balance())


# Задача 6 
class Teacher:
    def work(self):
        print("Обучает")


class Doctor:
    def work(self):
        print("Лечит")


class Driver:
    def work(self):
        print("Водит машину")


workers = [Teacher(), Doctor(), Driver()]

for worker in workers:
    worker.work()