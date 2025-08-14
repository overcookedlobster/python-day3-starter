# Sub-Task 2: Rock, Paper, Scissors Game
import random

def get_computer_choice():
    """Randomly selects and returns 'rock', 'paper', or 'scissors'."""
    # TODO: Use random.choice() on a list of options.
    return "rock" # Placeholder

def get_player_choice():
    """Prompts the player for their choice and returns it."""
    # TODO: Use input() to get the player's choice.
    return "rock" # Placeholder

def get_winner(computer_choice, player_choice):
    """
    Determines the winner based on the choices.
    Returns: 'player', 'computer', or 'tie'.
    """
    # TODO: Implement the game logic.
    # - If choices are the same, it's a tie.
    # - Rock crushes scissors.
    # - Scissors cuts paper.
    # - Paper covers rock.
    # Return the correct winner string.
    return "tie" # Placeholder

# --- Main Game Logic ---
# TODO: Call your functions to play a round of the game.
# 1. Get the computer's choice.
# 2. Get the player's choice.
# 3. Print both choices so the player knows what happened.
# 4. Call get_winner() to determine the result.
# 5. Print the result (e.g., "You win!", "You lose!", "It's a tie!").

comp_choice = "rock" # Placeholder
play_choice = "rock" # Placeholder
print(f"Computer chose: {comp_choice}, You chose: {play_choice}")

winner = "tie" # Placeholder
if winner == "player":
    print("You win!")
elif winner == "computer":
    print("You lose!")
else:
    print("It's a tie!")

