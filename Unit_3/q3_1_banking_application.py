# Name: Atul Kumar
# ERP : RU-25-10332
# Unit: 3 - Object-Oriented Programming in Python
# Question: 3.1 - Multi-Account Banking Application

from datetime import datetime


class InsufficientFundsError(Exception):
    pass


class BankAccount:
    total_accounts = 0       # class variable
    interest_rate = 4.0      # class variable (% per annum)
    OVERDRAFT_LIMIT = 0      # overdraft protection: balance can never go below this

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be exactly 10 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number   # protected
        self.holder = holder
        self.__balance = float(opening_balance)  # private
        self.transactions = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self.__balance

    def _log(self, kind, amount, note=""):
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transactions.append(f"{stamp} | {kind:<12}| {amount:>10.2f} | Bal: {self.__balance:.2f} {note}")

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if self.__balance - amount < self.OVERDRAFT_LIMIT:
            raise InsufficientFundsError(f"Insufficient funds. Available: {self.__balance:.2f}")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        if other is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        other.deposit(amount)
        self._log("TRANSFER-OUT", amount, f"-> {other.account_number}")
        other._log("TRANSFER-IN", amount, f"<- {self.account_number}")

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100 / 12  # one month
        self.__balance += interest
        self._log("INTEREST", interest)
        return interest

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 10

    def __str__(self):
        return f"[{self._account_number}] {self.holder:<15} Balance: Rs. {self.__balance:,.2f}"


def pick(accounts, label="Account number"):
    num = input(f"{label}: ").strip()
    if num not in accounts:
        print("  Account not found.")
        return None
    return accounts[num]


def amount_input():
    return float(input("Amount: "))


def main():
    accounts = {}
    while True:
        print("\n===== BANK MENU =====")
        print("1.Create account 2.Deposit 3.Withdraw 4.Transfer 5.Show account")
        print("6.Statement 7.Add monthly interest 8.Change interest rate 9.Bank summary 0.Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "0":
                break
            elif ch == "1":
                num = input("New 10-digit account number: ").strip()
                if num in accounts:
                    print("  Account already exists.")
                    continue
                name = input("Holder name: ").strip()
                bal = float(input("Opening balance: "))
                accounts[num] = BankAccount(num, name, bal)
                print("  Account created.")
            elif ch == "2":
                acc = pick(accounts)
                if acc:
                    acc.deposit(amount_input()); print("  Deposited.", acc)
            elif ch == "3":
                acc = pick(accounts)
                if acc:
                    acc.withdraw(amount_input()); print("  Withdrawn.", acc)
            elif ch == "4":
                src = pick(accounts, "From account")
                dst = pick(accounts, "To account") if src else None
                if src and dst:
                    src.transfer(dst, amount_input()); print("  Transferred.\n ", src, "\n ", dst)
            elif ch == "5":
                acc = pick(accounts)
                if acc: print(" ", acc)
            elif ch == "6":
                acc = pick(accounts)
                if acc: print("\n".join("  " + t for t in acc.transactions))
            elif ch == "7":
                acc = pick(accounts)
                if acc: print(f"  Interest credited: {acc.add_interest():.2f}")
            elif ch == "8":
                BankAccount.set_interest_rate(float(input("New rate (%): ")))
                print("  Rate updated to", BankAccount.interest_rate)
            elif ch == "9":
                print(f"  Total accounts: {BankAccount.total_accounts}, interest rate: {BankAccount.interest_rate}%")
            else:
                print("  Invalid choice.")
        except (ValueError, InsufficientFundsError) as e:
            print("  Error:", e)


if __name__ == "__main__":
    main()
