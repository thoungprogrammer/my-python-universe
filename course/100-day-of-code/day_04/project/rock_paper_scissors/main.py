import random
import art 

player_choice = int(input("What do you  choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))

all_art = [art.rock, art.paper, art.scissors]

computer_choice = random.randint(0,2)
computer_art = all_art[computer_choice]

if player_choice == 0:
    print(all_art[player_choice])
    print("Computer choose:")
    print(computer_art)
    if computer_choice == 0:
        print("It's a draw")
    elif computer_choice == 1:
        print("You win!")
    else :
        print("You lose")

elif player_choice == 1:
    print(all_art[player_choice])
    print("Computer choose:")
    print(computer_art)
    if computer_choice == 1:
        print("It's a draw")
    elif computer_choice == 0:
        print("You win!")
    else :
        print("You lose")

elif player_choice == 2:
    print(all_art[player_choice])
    print("Computer choose:")
    print(computer_art)
    if computer_choice == 2:
        print("It's a draw")
    elif computer_choice == 1:
        print("You win!")
    else :
        print("You lose")
else:
    print("You typed an invalid number, you lose!")