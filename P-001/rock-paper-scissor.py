# We need
import random
USER_CHOICES = ("rock", "paper", "scissors")



# User choice
def get_user_input():
    print("**** YOUR WELCOME ****\n")
    choice = input("Enter your choice (rock, paper, scissors):")
    while choice not in USER_CHOICES:
        choice = input("Enter your choice (rock, paper, scissors):")
        return choice
    


# Player choice
def get_player_input():
    player_choice = random.choice(USER_CHOICES)
    print(f"player choice was: {player_choice}")
    return player_choice


# Whos win?
def determine_winner(user_input, player_input):
    if user_input == player_input:
        return "DRAW :/\n"
    elif (user_input == "rock" and player_input == "scissor") \
            or (user_input == "scissor" and player_input == "paper") \
            or (user_input == "paper" and player_input == "rock") :
        print ("YOU WON :)\n")
    else:
        print("PLAYER WON :(\n")


# Main
def main():
    user_input = get_user_input
    player_input = get_player_input
    determine_winner(get_user_input(), get_player_input())


# Play again
answer = 'y'
while answer == "y":
    main()
    answer = input("Do you want play again? (y/n):\n")
else :
    print("")
    print("****END OF PROGRAM****\n")