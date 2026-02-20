#Non OPP
#Bank Version 1
#Single Account
accountName=""
accountBalance=0
accountPassword=""

def newAccount(name,balance,password):
    global accountName,accountBalance,accountPassword
    accountName=name
    accountBalance=balance
    accountPassword=password

def show():
    global accountName,accountBalance,accountPassword
    print("Name:", accountName)
    print("Balance:", accountBalance)
    print("Password:", accountPassword)
    print()

def Balance(password):
    global accountName, accountBalance, accountPassword
    if password!=accountPassword:
        print("Incorrect Password")
        return None
    return accountBalance

def deposit(password,amountToDesposit):
    global accountName, accountBalance, accountPassword
    if amountToDesposit<0:
        print("You cannot deposit a negative amount!")
        return None
    if password!=accountPassword:
        print("Incorrect Password")
    accountBalance+=amountToDesposit
    return accountBalance

def withdraw(password,amountToWithdraw):
    global accountName, accountBalance, accountPassword
    if amountToWithdraw<0:
        print("You cannot withdraw a negative amount!")
        return None
    if amountToWithdraw>accountBalance:
        print("You cannot withdraw more than you have in your account")
        return None
    if password!=accountPassword:
        print("Incorrect Password")
        return None

    accountBalance-=amountToWithdraw
    return accountBalance

newAccount("Joe",100,"soup")

while True:
        print()
        print("Press b to get the balance")
        print("Press d to make a despoit")
        print("Press w to make a withdraw")
        print("Press s to show the account")
        print("Press q to quit")
        print()

        action=input("What do you want to do? ")
        action=action.lower()
        action=action[0]
        if action=="b":
            print("Balance")
            userPassword=input("Please enter your password: ")#.strip()
            theBalance=Balance(userPassword)
            if theBalance is not None:
                print("Your balance is", theBalance)

        if action=="d":
            print("Deposit")
            userDepositAmount=input("Please enter your deposit amount: ")
            userDepositAmount=int(userDepositAmount)
            userPassword=input("Please enter your password: ")

            newBalance = deposit(userDepositAmount, userPassword)
            if newBalance is not None:
                print('Your new balance is:', newBalance)

        elif action == 's':  # show
            print('Show:')
            show()

        elif action == 'q':
            break

        elif action == 'w':
            print('Withdraw:')

            userWithdrawAmount = input('Please enter the amount to withdraw: ')
            userWithdrawAmount = int(userWithdrawAmount)
            userPassword = input('Please enter the password: ')

            newBalance = withdraw(userWithdrawAmount, userPassword)
            if newBalance is not None:
                print('Your new balance is:', newBalance)

print('Done')



















