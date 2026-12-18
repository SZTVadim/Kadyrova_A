# Задание 1.
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def get_info(self):
        return f"'{self.title}' автор {self.author}, {self.pages} стр."

    def is_long(self):
        return self.pages > 300


book1 = Book("Мастер и Маргарита", "Михаил Булгаков", 480)
book2 = Book("Цветы для Элджернона", "Дэниел Киз", 288)
book3 = Book("Три товарища", "Эрих Мария Ремарк", 560)


print(book1.get_info())
print("Длинная книга:", book1.is_long())

print(book2.get_info())
print("Длинная книга:", book2.is_long())

print(book3.get_info())
print("Длинная книга:", book3.is_long())


# Задание 2.
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            return True
        else:
            print("Недостаточно средств")
            return False

    def get_balance(self):
        return self.balance


account = BankAccount("Анастасия", 2500)


account.deposit(1500)

print("Снятие 1000 рублей:", account.withdraw(1000))

print("Снятие 5000 рублей:", account.withdraw(5000))

print("Владелец счёта:", account.owner)
print("Текущий баланс:", account.get_balance())
