# We need to import the 'random' module to let the computer pick a random number.
# Think of this like opening a toolbox that has a random number generator inside.
import random

# Generate a random whole number (integer) between 1 and 100, and store it in a variable.
secret_number = random.randint(1, 100)

# Print a message to the screen so the player knows the game has started.
print("I'm thinking of a number between 1 and 100")

# This is a 'flag' variable. We set it to False because the user hasn't guessed the number yet.
# We will use this to keep the game running until the player wins.
guessed_correctly = False

# This 'while' loop keeps repeating the code inside it as long as guessed_correctly is False.
while guessed_correctly == False:
    
    # input() asks the player to type something on the screen. 
    # int() converts what they typed from text (a string) into a whole number (an integer).
    # We save their number in the variable 'guess'.
    guess = int(input("Take a guess: "))

    # Now we check if their guess exactly matches the secret number.
    if guess == secret_number:
        print("You got it! Congratulations!")
        
        # Since they won, we change the flag to True. 
        # This breaks the while loop and ends the game!
        guessed_correctly = True
        
    # If they didn't win, we check if their guess was smaller than the secret number.
    elif guess < secret_number:
        print("Too low! Try again.")
        
    # If the guess wasn't exact, and it wasn't too low, it MUST be too high.
    else:
        print("Too high! Try again.")