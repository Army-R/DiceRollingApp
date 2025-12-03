# Import necessary modules
import random

# ~~ Rolling the dices ~~

# Return a list of integers with lenght num_dice
def roll_dice(num_dice):
    roll_results = []
    for i in range(num_dice):
        roll = random.randint(1, 6)
        roll_results.append(roll)
    return roll_results

# ~~ App's main code block ~~

# Ask the user until provides a valid number or exit the program
def num_dice():
    while True:
        try:
            print("\nType 0 to exit the program.\n")
            user_input = int(input("How many dices would you like to roll? [1-6]: "))
            
            # Exit the program if the user inputs 0
            if user_input == 0:
                print("\nExiting the program. Goodbye!\n")
                exit()

            # Validate user's input is a number between 1 and 6
            elif 1 <= user_input <= 6:
                return user_input
            else:
                print("\nPlease enter a number between 1 and 6.\n")
        # Raise an error if the input is not a number
        except ValueError:
            print("\nInvalid input. Please enter a valid number.\n")


# Play the game
while True:
    roll = roll_dice(num_dice())
    print(f"\nYou rolled: {roll}\n")