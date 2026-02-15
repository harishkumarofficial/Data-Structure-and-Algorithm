class CUB:

    def __init__(self, acc_no, balance):
        self._acc_no = acc_no     # private variable
        self.__balance = balance  # Mangling variable

    def deposit(self, dep_amount):
        if dep_amount > 0:
            self.__balance += dep_amount
            print(f"deposit amount {dep_amount}, total amount {self.__balance}")
        else:
            print("Invalid Deposit Amount")

    def withdraw(self, withdraw_amount):
        if 0 < withdraw_amount <= self.__balance:
            self.__balance -= withdraw_amount
            print(f"withdraw amount {withdraw_amount}, remaining amount {self.__balance}")
        else:
            print("Can't withdraw")

    def get_balance(self):
        print(f"Your Remaining Balance: {self.__balance}")

value = CUB("123", 200)
value.withdraw(2)
value.get_balance()
print(value._CUB__balance)


