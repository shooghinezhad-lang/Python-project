# START
import random
MAX_NUMBER = 20
MIN_NUMBER = 1
max_guess_counts = 3
# generate a random number
def generate_random_num():
    return random.randint(MIN_NUMBER, MAX_NUMBER)

# get user input as guess
def get_user_input():
    print(f"your number should be between {MIN_NUMBER},{MAX_NUMBER}\n")
    while True:
        try:
            user_input = int(input("Enter your guess: "))
        except ValueError:
            print("ENTER A VALID NUMBER NABS!!!")
        else:
            return user_input
        
# check guessed number
def check_guessed_number(user_input, random_number):
    return user_input == random_number

# main function for running application
def main():
    global max_guess_counts
    random_num = generate_random_num()
    print(f"random number is: {random_num}")
    while max_guess_counts > 0:
        user_input = get_user_input()
        if check_guessed_number(user_input,random_num):
            print("***YOU WIN***\n")
            break
        max_guess_counts -= 1
        print(f"guesses left: {max_guess_counts}")
    else:
        print("\n") 
        print("****You just a LOZER****\n")

# Play angan

play = 'y'
while play == "y":

    play = input("Do you like play again?? (y/n)")
if play:
    main()
else :
    print('')
    print("*************")
    print("*****END*****")
    print("*************")
