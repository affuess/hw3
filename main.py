import math
from datetime import datetime, timedelta

class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(self.value + other.value)

    def __sub__(self, other):
        return Number(self.value - other.value)

    def __mul__(self, other):
        return Number(self.value * other.value)

    def __truediv__(self, other):
        if other.value == 0:
            raise ZeroDivisionError("Помилка: Ділення на нуль!")
        return Number(self.value / other.value)

    def __str__(self):
        return str(self.value)


class Fraction:
    def __init__(self, numerator, denominator):
        if denominator == 0:
            raise ValueError("Знаменник не може бути нулем.")
        common = math.gcd(numerator, denominator)
        self.num = numerator // common
        self.den = denominator // common

    def __add__(self, other):
        new_num = self.num * other.den + other.num * self.den
        new_den = self.den * other.den
        return Fraction(new_num, new_den)

    def __sub__(self, other):
        new_num = self.num * other.den - other.num * self.den
        new_den = self.den * other.den
        return Fraction(new_num, new_den)

    def __mul__(self, other):
        return Fraction(self.num * other.num, self.den * other.den)

    def __truediv__(self, other):
        if other.num == 0:
            raise ZeroDivisionError("Помилка: Ділення на нульовий дріб!")
        return Fraction(self.num * other.den, self.den * other.num)

    def __str__(self):
        return f"{self.num}/{self.den}"


class Library:
    def __init__(self, name, address, book_count):
        self.name = name
        self.address = address
        self.book_count = book_count

    def __add__(self, value):
        return Library(self.name, self.address, self.book_count + value)

    def __sub__(self, value):
        return Library(self.name, self.address, max(0, self.book_count - value))

    def __iadd__(self, value):
        self.book_count += value
        return self

    def __isub__(self, value):
        self.book_count = max(0, self.book_count - value)
        return self

    def __lt__(self, other): return self.book_count < other.book_count

    def __gt__(self, other): return self.book_count > other.book_count

    def __le__(self, other): return self.book_count <= other.book_count

    def __ge__(self, other): return self.book_count >= other.book_count

    def __eq__(self, other): return self.book_count == other.book_count

    def __ne__(self, other): return self.book_count != other.book_count

    def __str__(self):
        return f"Бібліотека '{self.name}' ({self.address}): {self.book_count} книг"


class Date:
    def __init__(self, day, month, year):
        self.dt = datetime(year, month, day)

    def __sub__(self, other):
        delta = self.dt - other.dt
        return abs(delta.days)

    def __add__(self, days):
        new_date = self.dt + timedelta(days=days)
        return Date(new_date.day, new_date.month, new_date.year)

    def __str__(self):
        return self.dt.strftime("%d.%m.%Y")


if __name__ == "__main__":
    print("Завдання 1")
    num1 = Number(15)
    num2 = Number(4)
    print(f"{num1} + {num2} = {num1 + num2}")
    print(f"{num1} - {num2} = {num1 - num2}")
    print(f"{num1} * {num2} = {num1 * num2}")
    print(f"{num1} / {num2} = {num1 / num2}")

    print("Завдання 2")
    f1 = Fraction(1, 2)  # 1/2
    f2 = Fraction(1, 3)  # 1/3
    print(f"{f1} + {f2} = {f1 + f2}")  # 5/6
    print(f"{f1} - {f2} = {f1 - f2}")  # 1/6
    print(f"{f1} * {f2} = {f1 * f2}")  # 1/6
    print(f"{f1} / {f2} = {f1 / f2}")  # 3/2

    print("Завдання 3")
    lib_central = Library("Центральна", "вул. Хрещатик, 1", 1200)
    lib_scout = Library("Дитяча", "вул. Миру, 5", 800)

    print(f"Початкова {lib_central}")
    lib_central += 300
    print(f"Після додавання книг (+= 300): {lib_central}")

    print(f"Чи в Центральній більше книг, ніж в Дитячій? {lib_central > lib_scout}")
    print(f"Чи рівна кількість книг? {lib_central == lib_scout}")

    print("Завдання 4")
    date1 = Date(27, 5, 2026)
    date2 = Date(15, 5, 2026)
    print(f"Дата 1: {date1} | Дата 2: {date2}")
    print(f"Різниця між датами: {date1 - date2} днів")
    print(f"Дата 2 + 20 днів: {date2 + 20}")