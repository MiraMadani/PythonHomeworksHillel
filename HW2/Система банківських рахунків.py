class BankAccount:
    def __init__(self,owner,account_number, balance):
        self.owner=owner
        self.account_number=account_number
        self._balance=balance

    def deposit(self,amount):
        if amount >0:
            self._balance+=amount
        else:
            print("You cannot deposit negative amount")
    def withdraw(self,amount):
        if amount<0:
            print("You cannot withdraw negative amount")
        if self._balance>=amount:
            self._balance-=amount
        else:
            print("Not enough money")
    def transfer(self,other_account,amount):

        if self.account_number!=other_account.account_number and self.get_balance()>=amount and amount>0:
            self.withdraw(amount)
            other_account.deposit(amount)
        elif amount<0:
            print("You cannot transfer negative amount")

        else:
            print("You ca not transfer to your own account")

    def get_balance(self):
        return self._balance
    def set_balance(self,balance):
        self._balance=balance

    def __str__(self):
        return "Owner: "+str(self.owner)+" Account Number: "+str(self.account_number)+" Balance: "+str(self._balance)

    def __eq__(self, other):
        return  self.account_number==other.account_number

    def __lt__(self,other):
        return self._balance<other._balance




class SavingsAccount(BankAccount):
    def __init__(self,owner,account_number,balance,interest=0):
        super().__init__(owner,account_number,balance)
        if(interest>0):
            self.interest=interest

    def add_interest(self):
        self.set_balance(self.interest*self.get_balance()/100 +self.get_balance())





class BusinessAccount(BankAccount):
    def __init__(self, owner, account_number, balance, credit_lim):
        super().__init__(owner, account_number, balance)
        self.credit_lim=credit_lim

    def set_credit_lim(self,credit_lim):
        if credit_lim>0:
            self.credit_lim=credit_lim
        else:
            print("You can't use credit below 0")

    def deposit_credit(self,amount):
        if amount<=self.credit_lim and  amount>0:
            self.credit_lim-=amount



account1=BankAccount("Mira Madani",1223455,2000)
account2=BankAccount("Leon Kenedy",1223456,3000)

account3=BusinessAccount("Haden Kristensen",1223777,100_000,20_000)
account4=SavingsAccount("Morty",89223456,300,5)

account1.deposit(100)
print(str(account1))
account2.withdraw(100)
print(str(account2))

account1.transfer(account3,100)
print(str(account1))
print(str(account3))


print(str(account4))
account4.add_interest()
print(str(account4))

print(account1>account2)