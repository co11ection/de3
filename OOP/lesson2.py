#================ Принципы ООП =================
""" 
Парадигма(правила) по которым создаются классы

Наследование
Инкапсуляция
Полиморфизм
Абстракция
Ассоциация 
    Агрегация
    Композиция


1) Инкапсуляция - имеет 2 трактовки
1.1) Все атрибуты и методы относящиеся обьекту находятся внутри класса
1.2) Сокрытие данных или уровни доступа
Уровни доступа:
    1.2.1) Публичный --- element = 7 - доступ к атрибуту или методу доступен везде
    1.2.2) Защищенный --- _element = 7 - вне класса доступ закрыт
    1.2.3) Приватный ---- __element = 7 - не доступен нигде кроме класса где он создан
"""

class BankAccount:
    def __init__(self, username: str, card_number: str, balance: float = 0):
        self.username = username
        self._card_number = card_number
        self.__balance = balance
        
    def info(self):
        print(
            f"""
            Пользователь: {self.username}
            Номер карты: {self._card_number}
            Баланс: {self.__balance}
            """
        )
    
    #getter
    def get_balance(self):
        return self.__balance
    
    # setter
    def deposit(self, amount: float):
        self.__balance += amount


aktans_account = BankAccount('aktan', '416978765885')
aktans_account.info()
print(aktans_account.username)
print(aktans_account._card_number)
# print(aktans_account.__balance) Выкинет ошибку
# print(aktans_account._BankAccount__balance) обходной путь(ДЕЛАТЬ НЕ СОВЕТУЕТСЯ)
print(aktans_account.get_balance())
aktans_account.deposit(500)
print(aktans_account.get_balance())
aktans_account.deposit(25000)
print(aktans_account.get_balance())


# ============== Наследование ==============
""" 
Наследование - позволяет передавать от родительского класса дочернему классу все его методы и атрибуты
"""

class Animal:
    def __init__(self, legs):
        self.legs = legs
        
    def eat(self):
        return 'Может кушать'
    

class Dog(Animal):
    def __init__(self, legs, ears, nose):
        super().__init__(legs)
        self.ears = ears
        self.nose = nose
    
    def bark(self):
        return "Гав гав!!!"
    
    def eat(self):
        return 'Кушает кость'
        

dog1 = Dog(4, 2, 'черный')
print(dog1.legs)
print(dog1.eat())
print(dog1.bark())


# ========ПРОЧИТАТЬ И УЗНАТЬ ВИДЫ НАСЛЕДОВАНИЯ==========

# Создать класс Transport - родительский класс с методом move()
# Создать дочерний класс Car - который наследуется от родительского  и вывести метод move через дочерний класс


class Transport:
    def move(self):
        return 'Транспорт двигается'
    
class Car(Transport):
    pass

car1 = Car()
print(car1.move())


# Полиморфизм
print(5 + 5) # 10
print('5' + '5') # 55


class Animal:
    def __init__(self, legs):
        self.legs = legs
        
    def eat(self):
        return 'Может кушать'
    

class Dog(Animal):
    def __init__(self, legs, ears, nose):
        super().__init__(legs)
        self.ears = ears
        self.nose = nose
    
    def bark(self):
        return "Гав гав!!!"
    
    def eat(self):
        return 'Кушает кость'

class Cat(Animal):
    def __init__(self, legs, ears, nose):
        super().__init__(legs)
        self.ears = ears
        self.nose = nose
    
    def eat(self):
        return 'Кушает вискас'
    


dog1 = Dog(4, 2, 'черный')
cat1 = Cat(4, 2, 'черный')

print(dog1.eat())
print(cat1.eat())

# Абстракция - Правильная постройка классов
# Пользователь видит только главное, а все остальное в абстракции
# так же нужна для правильности полиморфизма

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Square(Shape):
    def __init__(self, side):
        self.side = side
        
    def area(self):
        return self.side ** 2
    
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
        
    def area(self):
        return 3.14 * self.radius ** 2
    
sq1 = Square(4)
print(sq1.area())

ci1 = Circle(2)
print(ci1.area())


# Ассоциация - про связи
# Агрегация - слабая связь

class Motor:
    def start(self):
        print("Мотор завелся")
    
e_100 = Motor()

class Car:
    def __init__(self, motor):
        self.motor = motor
        
    def start(self):
        self.motor.start()
        
nissan = Car(e_100)
nissan.start()

# Композиция - сильная связь

class Motor:
    def start(self):
        print("Мотор завелся")
    

class Car:
    def __init__(self, motor):
        self.motor = Motor()
        
    def start(self):
        self.motor.start()
        
nissan = Car(e_100)
nissan.start()

# SOLID

# CRUD 
# C - create
# R - read
# U - update
# D - delete