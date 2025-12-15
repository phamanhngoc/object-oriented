#Any number of accounts - with lists

accountNameList=[]
accountBalanceList=[]
accountPasswordList=[]

def newAccount(name,balance,password):
    global accountNameList,accountBalanceList,accountPasswordList
    accountNameList.append(name)
    accountBalanceList.append(balance)
    accountPasswordList.append(password)

def show(accountNumber):
    global accountNameList,accountBalanceList,accountPasswordList
    print('Account',accountNumber)
    print('Name',accountNameList[accountNumber])
    print('Balance',accountBalanceList[accountNumber])
    print('Password',accountPasswordList[accountNumber])
    print()

def Balance(accountNumber,password):
    global accountNameList,accountBalanceList,accountPasswordList
    if password!=accountPasswordList[accountNumber]:
        print('Incorrect Password')
        return None
    return accountBalanceList[accountNumber]


def deposit(accountNumber, amountToDeposit, password):
    global accountNamesList, accountBalancesList, accountPasswordsList
    if amountToDeposit < 0:
        print('You cannot deposit a negative amount!')
        return None

    if password != accountPasswordsList[accountNumber]:
        print('Incorrect password')
        return None

    accountBalancesList[accountNumber] = accountBalancesList[accountNumber] + amountToDeposit
    return accountBalancesList[accountNumber]


def withdraw(accountNumber, amountToWithdraw, password):
    global accountNamesList, accountBalancesList, accountPasswordsList
    if amountToWithdraw < 0:
        print('You cannot withdraw a negative amount')
        return None

    if password != accountPasswordsList[accountNumber]:
        print('Incorrect password for this account')
        return None

    if amountToWithdraw > accountBalancesList[accountNumber]:
        print('You cannot withdraw more than you have in your account')
        return None

    accountBalancesList[accountNumber] = accountBalancesList[accountNumber] - amountToWithdraw
    return accountBalancesList[accountNumber]


#create two accounts
print("Joe's Bank Account", len(accountNameList))
newAccount("joe",100,'soup')
print("Marry's Bank Account", len(accountBalanceList))
newAccount("mary",12345,'nuts')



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

