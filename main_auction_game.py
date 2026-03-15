# aunction game file
from auction_art import logo
print(logo)

continues = False
name = str(input("Enter your name: \n"))
bidding_amount = int(input("How much would you like to bid: \n"))
for spaces_rows in range(1,21):
    print()
print(logo)
namesecond = str(input("Enter your name: \n"))
second_bid = int(input("Enter your bid: \n"))

def aunction_more_or_less():
    if bidding_amount > second_bid:
        print(f"{name} has won the bid by bidding ${bidding_amount}")
    elif second_bid == bidding_amount:
        print("You both bid the same amount! Try to bid different amounts!")
    else:
        print(f"{namesecond} has won the bid by bidding ${second_bid}")
aunction_more_or_less()

againornot = str(input("Would you like to bid again? [yes/no] \n"))

if againornot == 'no':
    print(f"Goodbye {name} and {namesecond}!")
else:
    continues = True

while continues:
    for spaces_rows in range(1,21):
        print()
    print(logo)
    name = str(input("Enter your name: \n"))
    bidding_amount = int(input("How much would you like to bid: \n"))
    namesecond = str(input("Enter your name: \n"))
    second_bid = int(input("Enter your bid: \n"))

    aunction_more_or_less()

    again = input("Would you like to bid again? [yes/no] \n").lower()

    if again == 'no':
        continues = False
        print(f"Goodbye {name} and {namesecond}!")