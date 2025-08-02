
# ЗАДАЧА 1 — Класс Car
# 🇷🇺 Русский
# Создай класс Car с переменными brand, year, mileage.
# Добавь метод drive(km), который увеличивает пробег.
# Подсчитывай общее число машин через переменную класса total_cars.
# Пример:
# car1 = Car("BMW", 2020, 10000)
# car1.drive(500)
# print(car1.mileage)  # 10500
# print(Car.total_cars)  # 1

# 🇬🇧 English
# Create a class Car with variables brand, year, mileage.
# Add method drive(km) that increases mileage.
# Count total number of cars using a class variable total_cars.
# Example:
# car1 = Car("BMW", 2020, 10000)
# car1.drive(500)
# print(car1.mileage)  # 10500
# print(Car.total_cars)  # 1

# 🇹🇯 Тоҷикӣ
# Синфи Car соз намо, ки дорои brand, year, mileage бошад.
# Методи drive(km) илова кун, ки масофаро зиёд мекунад.
# Миқдори умумии мошинҳоро бо тағйирёбандаи синф ҳисоб намо.
# Намуна:
# car1 = Car("BMW", 2020, 10000)
# car1.drive(500)
# print(car1.mileage)  # 10500
# print(Car.total_cars)  # 1

# class Car:
#     total_cars = 0  

#     def __init__(self, brand, year, mileage=0):
#         self.brand = brand
#         self.year = year
#         self.mileage = mileage
#         Car.total_cars += 1 

#     def drive(self, km):
#         self.mileage += km  
        
# car1 = Car("BMW", 2020, 10000)
# car1.drive(500)
# print(car1.mileage)  
# print(Car.total_cars)  



# ЗАДАЧА 2 — Класс Student
# 🇷🇺 Русский
# Создай класс Student: name, список grades, методы add_grade(), average().
# Добавь class переменную school = "High School".
# Метод change_school(cls, new_name), и static метод is_passed(grade).
# Пример:
# s = Student("Ivan")
# s.add_grade(90)
# s.add_grade(70)
# print(s.average())  # 80.0
# print(Student.is_passed(50))  # False

# 🇬🇧 English
# Create class Student with name, grades list, methods add_grade(), average().
# Add class variable school = "High School".
# Add change_school(cls, new_name) and static method is_passed(grade).
# Example:
# s = Student("Ivan")
# s.add_grade(90)
# s.add_grade(70)
# print(s.average())  # 80.0
# print(Student.is_passed(50))  # False

# 🇹🇯 Тоҷикӣ
# Синфи Student соз намо: name, рӯйхати grades, методҳои add_grade(), average().
# Class-параметри school = "High School" илова кун.
# Методҳои change_school() ва is_passed(grade) илова кун.
# Намуна:
# s = Student("Ivan")
# s.add_grade(90)
# s.add_grade(70)
# print(s.average())  # 80.0
# print(Student.is_passed(50))  # False

# The class `Student` represents a student with attributes for name, grades, and school, along with
# methods for adding grades, calculating average, changing school name, and checking if a grade is
# passing.
# class Student:
#     school = "High School"  

#     def __init__(self, name):
#         self.name = name
#         self.grades = []  

#     def add_grade(self, grade):
#         self.grades.append(grade)  
#     def average(self):
#         return sum(self.grades) / len(self.grades) if self.grades else 0 

#     @classmethod
#     def change_school(cls, new_name):
#         cls.school = new_name 

#     @staticmethod
#     def is_passed(grade):
#         return grade >= 60  
    
# s = Student("Ivan")
# s.add_grade(90)
# s.add_grade(70) # 80.0
# print(Student.is_passed(50)) 



# ЗАДАЧА 3 — Класс BankAccount
# 🇷🇺 Русский
# Создай класс BankAccount с приватным balance, методами:
# deposit(), withdraw(), get_balance().
# Инкапсулируй данные.
# Пример:
# acc = BankAccount("Ali", 1000)
# acc.deposit(500)
# acc.withdraw(200)
# print(acc.get_balance())  # 1300


# 🇬🇧 English
# Create BankAccount class with private balance, methods:
# deposit(), withdraw(), get_balance().
# Use encapsulation.
# Example:
# acc = BankAccount("Ali", 1000)
# acc.deposit(500)
# acc.withdraw(200)
# print(acc.get_balance())  # 1300


# 🇹🇯 Тоҷикӣ
# Синфи BankAccount соз бо balance (махфӣ), методҳои:
# deposit(), withdraw(), get_balance().
# Аз инкапсулясия истифода кун.
# Намуна:
# acc = BankAccount("Ali", 1000)
# acc.deposit(500)
# acc.withdraw(200)
# print(acc.get_balance())  # 1300

# class BankAccount:
#     def __init__(self, owner, initial_balance=0):
#         self.__owner = owner  
#         self.__balance = initial_balance  

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount  
#         else:
#             raise ValueError("Deposit amount must be positive")  

#     def withdraw(self, amount):
#         if 0 < amount <= self.__balance:
#             self.__balance -= amount  
#         else:
#             raise ValueError("Invalid withdrawal amount")  

#     def get_balance(self):
#         return self.__balance
    
# acc = BankAccount("Ali", 1000)
# acc.deposit(500)
# acc.withdraw(200)
# print(acc.get_balance())  



# ЗАДАЧА 4 — Класс Employee → Manager
# 🇷🇺 Русский
# Класс Employee: имя, зарплата, метод get_info().
# Класс Manager — наследует Employee, добавляет поле department и переопределяет get_info().
# Пример:
# em = Employee("Ivan", 3000)
# mg = Manager("Anna", 5000, "IT")
# print(em.get_info())  # Ivan получает 3000
# print(mg.get_info())  # Anna получает 5000 и управляет IT


# 🇬🇧 English
# Class Employee: name, salary, method get_info().
# Class Manager inherits Employee, adds department and overrides get_info().
# Example:
# em = Employee("Ivan", 3000)
# mg = Manager("Anna", 5000, "IT")
# print(em.get_info())  # Ivan earns 3000
# print(mg.get_info())  # Anna earns 5000 and manages IT


# 🇹🇯 Тоҷикӣ
# Синфи Employee: name, salary, методи get_info().
# Синфи Manager — аз Employee мерос мегирад, майдони department илова мекунад ва get_info()-ро иваз мекунад.
# Намуна:
# em = Employee("Ivan", 3000)
# mg = Manager("Anna", 5000, "IT")
# print(em.get_info())  # Ivan 3000 мегирад
# print(mg.get_info())  # Anna 5000 мегирад ва IT-ро идора мекунад


# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def get_info(self):
#         return f"{self.name} получает {self.salary}"
    
# class Manager(Employee):
#     def __init__(self, name, salary, department):
#         super().__init__(name, salary)
#         self.department = department

#     def get_info(self):
#         return f"{self.name} получает {self.salary} и управляет {self.department}"
    
# em = Employee("Ivan", 3000)
# mg = Manager("Anna", 5000, "IT")
# print(em.get_info())  
# print(mg.get_info()) 



# ЗАДАЧА 5 — Класс Rectangle
# 🇷🇺 Русский
# Поля: ширина и высота. Методы: area(), perimeter(), is_square()
# Переопредели __eq__ для сравнения площадей.
# Пример:
# r1 = Rectangle(5, 5)
# r2 = Rectangle(10, 2.5)
# print(r1 == r2)  # True


# 🇬🇧 English
# Fields: width and height. Methods: area(), perimeter(), is_square()
# Override __eq__ to compare areas.
# Example:
# r1 = Rectangle(5, 5)
# r2 = Rectangle(10, 2.5)
# print(r1 == r2)  # True


# 🇹🇯 Тоҷикӣ
# Майдонҳо: паҳноӣ ва баландӣ. Методҳо: area(), perimeter(), is_square()
# Методи __eq__-ро барои муқоисаи масоҳат навис.
# Намуна:
# r1 = Rectangle(5, 5)
# r2 = Rectangle(10, 2.5)
# print(r1 == r2)  # True

# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.width * self.height

#     def perimeter(self):
#         return 2 * (self.width + self.height)

#     def is_square(self):
#         return self.width == self.height

#     def __eq__(self, other):
#         if isinstance(other, Rectangle):
#             return self.area() == other.area()
#         return False
    
# r1 = Rectangle(5, 5)
# r2 = Rectangle(10, 2.5)
# print(r1 == r2)


# ЗАДАЧА 6 — Класс Figure → Circle, Square
# 🇷🇺 Русский
# Создай базовый класс Figure с методом area(). Подклассы Circle(radius) и Square(side) реализуют area().
# Пример:
# figures = [Circle(2), Square(3)]
# for f in figures:
#     print(f.area())


# 🇬🇧 English
# Create base class Figure with method area(). Subclasses Circle(radius) and Square(side) implement area().
# Example:
# figures = [Circle(2), Square(3)]
# for f in figures:
#     print(f.area())


# 🇹🇯 Тоҷикӣ
# Синфи асосии Figure бо методи area() соз. Зерсинфҳои Circle(radius) ва Square(side) методро татбиқ кунанд.
# Намуна:
# figures = [Circle(2), Square(3)]
# for f in figures:
#     print(f.area())



# ЗАДАЧА 7 — Класс Point с магическими методами
# 🇷🇺 Русский
# Класс Point(x, y). Реализуй __add__, __eq__, __str__
# Пример:
# p1 = Point(1, 2)
# p2 = Point(3, 4)
# p3 = p1 + p2
# print(p3)        # Point(4, 6)
# print(p1 == p2)  # False



# 🇬🇧 English
# Class Point(x, y). Implement __add__, __eq__, __str__
# Example:
# p1 = Point(1, 2)
# p2 = Point(3, 4)
# p3 = p1 + p2
# print(p3)        # Point(4, 6)
# print(p1 == p2)  # False



# 🇹🇯 Тоҷикӣ
# Синфи Point(x, y). Методи __add__, __eq__, __str__-ро навис.
# Намуна:
# p1 = Point(1, 2)
# p2 = Point(3, 4)
# p3 = p1 + p2
# print(p3)        # Point(4, 6)
# print(p1 == p2)  # False


# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def __add__(self, other):
#         if isinstance(other, Point):
#             return Point(self.x + other.x, self.y + other.y)
#         return print('not found')

#     def __eq__(self, other):
#         if isinstance(other, Point):
#             return self.x == other.x and self.y == other.y
#         return print('not found')

#     def __str__(self):
#         return f"Point({self.x}, {self.y})"
    
# p1 = Point(1, 2)
# p2 = Point(3, 4)
# p3 = p1 + p2
# print(p3)        
# print(p1 == p2)



# ЗАДАЧА 8 — Класс User
# 🇷🇺 Русский
# Поля: username, email, role. class переменная user_count. Метод info().
# Classmethod get_total_users(). Staticmethod validate_email(email).
# Пример:
# print(User.validate_email("test@mail.com"))  # True


# 🇬🇧 English
# Fields: username, email, role. class variable user_count. Method info().
# Classmethod get_total_users(). Staticmethod validate_email(email).
# Example:
# print(User.validate_email("test@mail.com"))  # True



# 🇹🇯 Тоҷикӣ
# Майдонҳо: username, email, role. Тағйирёбандаи синф user_count. Метод info().
# Classmethod get_total_users(). Staticmethod validate_email(email).
# Намуна:
# print(User.validate_email("test@mail.com"))  # True

# class User:
#     user_count = 0  

#     def __init__(self, username, email, role):
#         self.username = username
#         self.email = email
#         self.role = role
#         User.user_count += 1  

#     def info(self):
#         return f"User: {self.username}, Email: {self.email}, Role: {self.role}"

#     @classmethod
#     def get_total_users(cls):
#         return cls.user_count  

#     @staticmethod
#     def validate_email(email):
#         return "@" in email and "." in email.split("@")[-1]
    
    
# print(User.validate_email("test@mail.com"))



# ЗАДАЧА 9 — Абстрактный класс Transport
# 🇷🇺 Русский
# Создай абстрактный класс Transport с методом move(). Подклассы: Car, Bike — реализуют move().
# Пример:
# t = [Car(), Bike()]
# for obj in t:
#     obj.move()



# 🇬🇧 English
# Create abstract class Transport with method move(). Subclasses: Car, Bike implement move().
# Example:
# t = [Car(), Bike()]
# for obj in t:
#     obj.move()


# 🇹🇯 Тоҷикӣ
# Синфи абстрактии Transport бо методи move() соз. Зерсинфҳо: Car, Bike методро татбиқ кунанд.
# Намуна:
# t = [Car(), Bike()]
# for obj in t:
#     obj.move()

# class Transport:
    
    
#     def move(self):
#         pass    
    
# class Car(Transport):
#     def move(self):
#         print("Car is moving on the road")
        
        
# class Bike(Transport):
    
#     def move(self):
#         print("Bike is pedaling on the path")
        
        
# t = [Car(), Bike()]
# for obj in t :
#     obj.move()


    








# ЗАДАЧА 10 — Система Library
# 🇷🇺 Русский
# Классы: Book(title, author), Library (all_books — class переменная), методы add_book(), show_books()
# User(name) — может брать книги методом borrow_book(book). Список книг инкапсулирован.


# 🇬🇧 English
# Classes: Book(title, author), Library (all_books — class variable), methods add_book(), show_books()
# User(name) — can borrow books using borrow_book(book). Book list is encapsulated.


# 🇹🇯 Тоҷикӣ
# Синфҳо: Book(title, author), Library (all_books — параметри синф), методҳо add_book(), show_books()
# User(name) метавонад китобҳоро бо методи borrow_book(book) бигирад. Рӯйхати китобҳо инкапсуляция шудааст.


class Book:

    def __init__(self,book,title,author):
        self.book = book
        self.title = title
        self.author = author

class Library:

    all_books = []
        
    @classmethod
    def add_book(cls,book):
        cls.all_books.append(book)

    @classmethod
    def show_books(cls):
        for book in cls.all_books:
            print(f'Title: {book.title}, author: {book.author}')

class User:

    def __init__(self,name):
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, book):
        if book in Library.all_books:
            self.borrowed_books.append(book)
            Library.all_books.remove(book)
            print(f"{self.name} borrowed {book.title} by {book.author}.")
        print(f"{book.title} is not add in  library.")


book1 = Book("Romeo and Juliet", "History",'Shekspear')
book2 = Book("Maktabi kuhna", 'Dar borai guzashtai xud',"Sadriddin Aini")

Library.add_book(book1)
Library.add_book(book2)

Library.show_books()

user = User("Shahriyor")
user.borrow_book(book1)


