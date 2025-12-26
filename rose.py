#banking program


user_num = "1234-5678-8765-4321"
user_pin = "0905"
balance = 0
is_running = True
rate_limit = 0


#functions
def show_balance(balance):
    print(f"Your Balance: {balance}")

def deposit(balance):
    print("How much do you want to deposit?")
    user_deposit = int(input("->"))
    if user_deposit <= 0:
        print("Deposit must be greater than zero.")
        return balance
    else:
        print("Deposit Successful!")
        return balance + user_deposit

def withdraw(balance):
    print("How much do you want to withdraw?")
    user_withdraw = int(input("->"))
    if user_withdraw > balance:
        print("You cannot withdraw more than you have!")
        return balance
    else:
        print("Withdraw Successful!")
        return balance - user_withdraw

while True:
    print("Good Day! Welcome to EmJe's Bank Program")
    print("===============")
    print("Card Number: ")
    user_card_number = input("->")
    print("===============")
    print("Card Pin: ")
    user_card_pin = input("->")
    print("===============")

    if user_card_number == user_num and user_card_pin == user_pin:
        print("You have successfully logged in!")
        last_four_digit = user_card_number[-4:]
        print(f"Welcome back, XXXX-XXXX-XXXX-{last_four_digit}!")
        is_running = True
    else:
        print("Card number or PIN is not recognized!")
        print("Please enter a valid card number!")
        rate_limit += 1
        is_running = False

    if rate_limit >= 3:
        print("You have reached the maximum login attempts.")
        break

    while is_running:
        print("===============")
        print("EmJe's Bank")
        choices = {
            1: "Show Balance",
            2: "Deposit",
            3: "Withdraw",
            4: "Exit"
        }
        for key, values in choices.items():
            print(f"{key:2}: {values}")
        user_chose = int(input("Enter your choice (1-4): "))
        if user_chose in choices:
            if user_chose == 1:
                show_balance(balance)

            elif user_chose == 2:
                balance = deposit(balance)

            elif user_chose == 3:
                balance = withdraw(balance)

            elif user_chose == 4:
                print("Thank you for using EmJe's Bank!")
                is_running = False

        else:
            print("Please enter a valid choice!")
