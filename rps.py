# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# HELPER FUNCTIONS AND IMPORTS
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
import random


def greeting():
    print("")
    print("Welcome to Rock, Paper, Scissors!")
    print("")


def determineWinner(pChoice, cChoice):
    if pChoice == "rock":
        if cChoice == "rock":
            print("")
            print(f"You and the computer chose {pChoice} - you tied!")
        elif cChoice == "paper":
            print("")
            print(f"You lose! You chose {pChoice} and the computer chose {cChoice}")
        else:
            print("")
            print(f"You won! You chose {pChoice} and the computer chose {cChoice}")

    elif pChoice == "paper":
        if cChoice == "rock":
            print("")
            print(f"You won! You chose {pChoice} and the computer chose {cChoice}")
        elif cChoice == "paper":
            print("")
            print(f"You and the computer chose {pChoice} - you tied!")
        else:
            print("")
            print(f"You lose! You chose {pChoice} and the computer chose {cChoice}")

    elif pChoice == "scissors":
        if cChoice == "rock":
            print("")
            print(f"You lose! You chose {pChoice} and the computer chose {cChoice}")
        elif cChoice == "paper":
            print("")
            print(f"You won! You chose {pChoice} and the computer chose {cChoice}")
        else:
            print("")
            print(f"You and the computer chose {pChoice} - you tied!")

    else:
        if cChoice == "dynamite":
            print("")
            print("You tied! Dynamite beats everything (except dynamite)!")
        else:
            print("")
            print("You win! Dynamite beats everything (except dynamite)!")


def getWinningMove(pChoice):
    if pChoice == "rock":
        return "paper"
    elif pChoice == "paper":
        return "scissors"
    elif pChoice == "scissors":
        return "rock"
    else:
        return "dynamite"


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION DEFINITION
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# 1. Take in a player choice (x)
#    a. Verify they chose rock, paper, or scissors (x)
# 2. Get a choice from the computer (x)
# 3. Compare the choices and determine the winner (x)
# 4. Prompt the next game (x)

def main():
    appOn = True
    while appOn:
        greeting()

        validPlayerInput = False
        while not validPlayerInput:
            print("")
            print("Make a choice (rock/paper/scissors)")
            playerChoice = input(" --> ").lower()
            if playerChoice in ["rock", "paper", "scissors", "dynamite"]:
                validPlayerInput = True
            else:
                print("Invalid choice - choose again!")

        compChanceToKnow = random.random()
        if compChanceToKnow <= .3:
            computerChoice = getWinningMove(playerChoice)
        else:
            computerChoice = random.choice(["rock", "paper", "scissors"])

        determineWinner(playerChoice, computerChoice)

        validNextGame = False
        while not validNextGame:
            print("")
            print("Would you like to play another game? (y/n)")
            anotherGame = input(" --> ").lower()
            if anotherGame in ["y", "yes", "sure", "ok", "okay", "no", "n", "exit", "quit"]:
                validNextGame = True
            else:
                print("Invalid choice - choose again!")

        if anotherGame in ["no", "n", "exit", "quit"]:
            appOn = False


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION CALL
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
main()