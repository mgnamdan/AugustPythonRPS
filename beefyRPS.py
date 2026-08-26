# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# CODE PLAN
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# I. Welcome/Options Menu
#   - Start
#   - Stats
#   - Settings
#   - Exit
# II. Start
#   - Display move choices
#   - Convert the player move to a number
#   - Get computer choice
#   - Compare the two
#   - Display the winner message
#   - Log win/loss
#   - Prompt another game (exit returns to welcome menu)
# III. Stats - Display win/loss record
#   - Organize by difficulty
#   - Exit returns to welcome menu
# IV. Settings
#   - Change the computer difficulty (easy is default)
#   - Reset stats
#   - Exit returns to welcome menu


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# HELPER FUNCTIONS AND IMPORTS
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def displayWelcomeMenu():
    print("")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("")
    print("             ROCK, PAPER, SCISSORS")
    print("")
    print("                   1. Play")
    print("                   2. Stats")
    print("                   3. Settings")
    print("                   4. Exit")
    print("")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("")


def playGame():
    pass


def displayMoves():
    pass


def determineWinner():
    pass


def winnerMessage():
    pass


def displayStats():
    pass


def displaySettings():
    pass


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION DEFINITION
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def main():
    options = {1: playGame,
               2: displayStats,
               3: displaySettings}


    appOn = True
    while appOn:

        validUserChoice = False
        while not validUserChoice:
            displayWelcomeMenu()
            userChoice = input(" --> ").lower()

            if userChoice in ["1", "1.", "1 play", "1. play", "play", "resume"]:
                userChoice = 1
                validUserChoice = True
            elif userChoice in ["2", "2.", "2 stats", "2. stats", "stats",]:
                userChoice = 2
                validUserChoice = True
            elif userChoice in ["3", "3.", "3 settings", "3. settings", "settings"]:
                userChoice = 3
                validUserChoice = True
            elif userChoice in ["4", "4.", "4 exit", "4. exit", "exit", "quit"]:
                validUserChoice = True
            else:
                print("")
                print("Invalid choice - please choose again")


        if userChoice in options.keys():
            options[userChoice]()
        else:
            appOn = False

        

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION CALL
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
main()
