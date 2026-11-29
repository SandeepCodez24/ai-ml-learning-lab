account_balance = 0
def deposit(balance, amount):
    if (amount > 0):
      return amount + balance
    print("Invalid amount to deposit")
    return balance
def withdraw(balance, amount):
    if (amount > 0):
      if (amount <= balance):
        return balance - amount
      print("Invaild: amount should be less than balance")
      return balance
    elif (amount <= 0):
      print("Invalid: amount")
      return balance
    else:
      return balance

def display_balance(balance):
  if (balance <= 0):
    print("Account Balance: ",balance)
  elif (balance > 0):
    print("Account Balance: ", balance)
  else: 
    return None

account_balance = deposit(account_balance, 7000)
display_balance(account_balance)
account_balance = withdraw(account_balance, 7000)
display_balance(account_balance)
