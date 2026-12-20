class BankAccount: 
    total_accounts = 0 
    total_balance = 0

    def __init__(self, name: str, balance: int) -> None:
        self.__name = name
        self.__balance = balance
        BankAccount.total_accounts += 1
        BankAccount.total_balance += balance

    @property
    def balance(self):
        print(f"{self.__name}'s balance: ${self.__balance}")

    def get_total_accounts():
        print(f"Total Accounts: {BankAccount.total_accounts}")

    def get_total_balance():
        print(f"Total Balance: ${BankAccount.total_balance}")


# TODO: Create two accounts
a = BankAccount("Alice", 1000)
b = BankAccount("Bob", 2000)
# TODO: Print the information using the mentioned format

a.balance
b.balance
BankAccount.get_total_accounts()
BankAccount.get_total_balance()
