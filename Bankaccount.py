
class Bankaccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")
        self._balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")

        self.balance += amount
        print("واریز با موفقیت انجام شد")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")

        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")

        self.balance -= amount
        print("برداشت با موفقیت انجام شد")

account = Bankaccount("Mehdi", 1000)

print("Owner:", account.owner)
print("Balance:", account.balance)

account.deposit(500)
print("Balance:", account.balance)

account.withdraw(200)
print("Balance:", account.balance)
