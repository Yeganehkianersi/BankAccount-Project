class BankAccount:

def __init__(self, owner, balance, is_active=True):
    self.owner = owner
    self.is_active = is_active
    self._history = []
    self.balance = balance

# مدیریت موجودی با Property
@property
def balance(self):
    return self._balance

@balance.setter
def balance(self, value):
    if not self.is_active:
        raise ValueError("حساب مسدود است")

    if value < 0:
        raise ValueError("موجودی نمی‌تواند منفی باشد")

    self._balance = value

# واریز وجه
def deposit(self, amount):
    if amount <= 0:
        raise ValueError("مبلغ واریزی باید مثبت باشد")

    self.balance += amount
    self._history.append(f"Deposit: {amount}")

# برداشت وجه
def withdraw(self, amount):
    if amount <= 0:
        raise ValueError("مبلغ برداشت باید مثبت باشد")

    if amount > self.balance:
        raise ValueError("موجودی کافی نیست")

    self.balance -= amount
    self._history.append(f"Withdraw: {amount}")

# تاریخچه تراکنش‌ها
@property
def history(self):
    return self._history.copy()

# تعداد تراکنش‌ها
def __len__(self):
    return len(self._history)

# دسترسی به تراکنش‌ها با ایندکس
def __getitem__(self, index):
    return self._history[index]

# نمایش اطلاعات حساب
def __str__(self):
    return f"حساب {self.owner} | موجودی: {self.balance} تومان"

def __repr__(self):
    return f"BankAccount({self.owner!r}, {self.balance!r})"

# مقایسه حساب‌ها
def __eq__(self, other):
    if not isinstance(other, BankAccount):
        return NotImplemented

    return self.balance == other.balance

def __lt__(self, other):
    if not isinstance(other, BankAccount):
        return NotImplemented

    return self.balance < other.balance

# جمع دو حساب
def __add__(self, other):
    if not isinstance(other, BankAccount):
        return NotImplemented

    new_owner = f"{self.owner} & {other.owner}"
    new_balance = self.balance + other.balance

    return BankAccount(new_owner, new_balance)

# عملگر +=
def __iadd__(self, amount):
    self.deposit(amount)
    return self

# غیرفعال کردن حساب
def close_account(self):
    self.is_active = False

# تبدیل موجودی به float
def __float__(self):
    return float(self.balance)

# بررسی وضعیت منطقی حساب
def __bool__(self):
    return self.is_active and self.balance > 0

#تابع اصلی برای تست پروژه

def main():

print("===== Bank Account Project =====")

# ساخت حساب اول
account = BankAccount("Ali", 5000)
print(account)

# واریز و برداشت
account.deposit(2000)
account.withdraw(1000)

print("\nTransaction History:")
print(account.history)

print("Number of Transactions:", len(account))

print("First Transaction:", account[0])

# تست موجودی منفی
try:
    account.balance = -500
except ValueError as error:
    print("\nError:", error)

# ساخت حساب دوم
acc2 = BankAccount("Reza", 3000)

# مقایسه حساب‌ها
print("\nAccounts Equal:", account == acc2)
print("Account > Acc2:", account > acc2)

# جمع دو حساب
acc3 = account + acc2
print("\nCombined Account:")
print(acc3)

# تست عملگر +=
acc2 += 1000
print("\nAcc2 Balance:", acc2.balance)
print("Acc2 History:", acc2.history)

# غیرفعال کردن حساب
account.close_account()

try:
    account.deposit(500)
except ValueError as error:
    print("\nError:", error)

# تبدیل نوع
print("\nFloat Balance:", float(account))

# بررسی وضعیت حساب
if account:
    print("Account is active and has balance.")
else:
    print("Account is inactive or has no balance.")

if __name__ == "__main__":
    main()