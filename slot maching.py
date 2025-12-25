import random
import time

symbol_dict={
    "A": 4,
    "B": 6,
    "C": 8,
    "D": 10,
}

symbol_value={
    "A": 10,
    "B": 5,
    "C": 4,
    "D": 3,
}

def get_spin():
    all_symbols=[]
    for symbol, num_symbols in symbol_dict.items():
        for _ in range(num_symbols):
            all_symbols.append(symbol)

    columns=[]
    for _ in range(3):
        column=[]
        current_symbols=all_symbols[:]
        for _ in range(3):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)

        columns.append(column)
    return columns


users={}
user_name=input("What's your username? If you're a returning user, please enter the same username you've entered before: ")

with open("slot mahine users", "r") as file:
    for line in file:
        temp_name, money, spins = line.strip().split(",")
        users[temp_name]={"money":float(money), "spins":int(spins)}

for i in range(1, 21):
    dots= "." * (i % 3 + 1)
    print(f"Loading{dots}", end="")
    time.sleep(0.2)
    print("\r", end="")

def get_user():
    global users
    if user_name in users:
        print(f"Welcome back, {user_name}, you have ${round(users[user_name]["money"], 2)}")

    else:
        print(f"Welcome, {user_name}! A new account has been created under your name.\nYour current balance is: $1000")
        users[user_name]={"money" : 1000, "spins" : 0}

    return users[user_name]['money'], users[user_name]['spins']


def save_user():
    with open("slot mahine users", "w") as file:
        for name in users:
            file.write(f"{name},{users[name]['money']},{users[name]['spins']}\n")


money, total_spins=get_user()

print("To win the bet, you must get 3 of the same letter in one column. Each letter has a different chance of being displayed (different rarity), therefore each letter pays out higher than the last.")
time.sleep(2)
print("The letter A has a 10 times multiplier of your bet, B is 5 times, C is 4 times and D is 3 times your bet.")
time.sleep(2)

def get_bet():
    while True:
        try:
            user_bet=int(input("How much do you want to bet? "))
            if not 0<user_bet<=money:
                print("Invalid bet; please input an integer greater than 0 and less than your balance.")
            else:
                return user_bet
        except ValueError:
            print("Invalid bet; please input an integer greater than 0 and less than your balance.")


spins=0


while True:
    human_bet = get_bet()
    money-=human_bet

    time.sleep(1)

    pre_transpose=get_spin()


    for i in range(3):
        print(f"{pre_transpose[0][i]} | {pre_transpose[1][i]} | {pre_transpose[2][i]}")
        time.sleep(0.5)

    winnings = 0
    for line in range(3):
        symbol=pre_transpose[line][0]
        for a in range(1, 3):
            symbol_to_check=pre_transpose[line][a]
            if symbol_to_check!=symbol:
                break
        else:
            print(f"You won on reel {line+1}!!")
            winnings = human_bet/3 * symbol_value[symbol]
            money+=winnings
    if winnings==0:
        print("No luck :(")
    print(f"Your balance is: ${round(money, 2)}")

    spins+=1
    users[user_name]['money']=money
    users[user_name]['spins']+=spins
    save_user()


    if money<3:
        print(f"You don't have enough money to spin again! \n\nLifetime Stats: you lost ${round(1000-money, 2)} in {spins} spins.\nThanks for playing!")
        quit()


    play_again=input("Press enter to spin again. If you want quit, type any character on the keyboard then press enter: ")
    if play_again!="":
        break


if money<1000:
    print(f"Stats: you lost ${round(1000-money, 2)} in {spins} spins.\nThanks for playing!")
elif money>1000:
    print(f"Stats: you earned ${round(money-1000, 2)} in {spins} spins.\nThanks for playing!")
else:
    print(f"You had {users[user_name]["spins"]} spins, all just to break even at $1000 😒 \nYou should come back!")