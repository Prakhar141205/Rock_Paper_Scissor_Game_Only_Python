'''
WORKFLOW

1. input from the user
2. Computer choice (randomly selection happen)
3. print the result

LOGIC:

Cases:

A- Rock

Rock-Rock = tie
Rock-Paper = Paper win
Rock - Scissors = Rock wins

B- Paper

Paper - Paper = tie
Paper - Rock = Paper win
Paper - Scissor = Scissor wins

C - Scissor

Scissor - Scissor = tie
Scissor - Rock = Rock wins
Scissor - Paper = Scissor wins
'''


import random
item_list = ["Rock", "Paper", "Scissor"]

user_choice = input('Enter your choice ("Rock", "Paper", "Scissor") = ')

computer_choice = random.choice(item_list)

print(f"User choice = {user_choice} & Computer choice = {computer_choice}")


# cases 
## tie 

if user_choice == computer_choice:
    print(f"Both chooses same: TIE")

elif user_choice == "Rock":
    if computer_choice == "Paper":
        print(f"Paper cover Rock Hence Computer wins")
    else:
        print(f"Rock break Scissor Hence You win")


elif user_choice == "Paper":
    if computer_choice == "Rock":
        print(f"Paper cover Rock Hence You win")
    else:
        print(f"Scissor cut paper Hence Computer wins")


elif user_choice == "Scissor":
    if computer_choice == "Paper":
        print(f"Scissor cut paper\n YOU WIN")
    else:
        print(f"Rock break Scissor\n COMPUTER WINS")
