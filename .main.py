import random, string, os
import words
WORDS = words.getWords()

print('\x1b[38;2;255;255;255m')

def clear():
    os.system('cls')
    print('\n'*100)

def userInput(question, options, toClear=True):
    while True:
        if toClear:
            clear()
        
        print(question)
        for num, option in enumerate(options, start=1):
            print(f'{num}: {option}')

        choice = input('\n>> ')
        if choice.isdigit() and int(choice) in range(1, len(options)+1):
            return int(choice)

# I HATE PROGRAMMING UI CODE :japanese_ogre:
def displayBoard(spymaster=False, returnBoard=False):
    white = '\x1b[39m'

    # Returns the colour of a given tile
    def colour(x, y):
        if not spymaster and not board[x][y]['checked']:
            return '\x1b[39m'

        if spymaster and board[x][y]['checked']:
            return '\x1b[30m'
        
        if board[x][y]['colour'] == 'red':
            return '\x1b[31m'
        if board[x][y]['colour'] == 'blue':
            return '\x1b[34m'
        if board[x][y]['colour'] == 'white':
            return '\x1b[39m'
        if board[x][y]['colour'] == 'yellow':
            return '\x1b[33m'

    clear()

    string = ('''     1           2           3           4           5
   + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + +''')

    # Print stuff idk what do i say for this
    for i in range(5):
        string += (f'\n {i+1} + ' \
              f'{colour(i,0)}{board[i][0]["word"]}{white}{' '*(11-len(board[i][0]["word"]))} {colour(i,1)}{board[i][1]["word"]}{white}{' '*(11-len(board[i][1]["word"]))} ' \
              f'{colour(i,2)}{board[i][2]["word"]}{white}{' '*(11-len(board[i][2]["word"]))} {colour(i,3)}{board[i][3]["word"]}{white}{' '*(11-len(board[i][3]["word"]))} ' \
              f'{colour(i,4)}{board[i][4]["word"]}{white}{' '*(11-len(board[i][4]["word"]))} +')

        if i != 4:
            string += ('\n   +                                                             +')
    string += ('\n   + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + +')

    if returnBoard:
        return string

    print(string)

boardWords = []
board = [
    [{'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}],
    [{'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}],
    [{'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}],
    [{'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}],
    [{'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}, {'word':'','colour':'white','checked':False}],
]

# Returns the coordinate of a random tile on the board, used for colours
def random_tile():
    return [random.randint(0, len(board[0])-1), random.randint(0, len(board)-1)]

# Create Seed
clear()
choice = input('Enter the seed: ').lower()
for i in string.punctuation + ' ':
    choice = choice.replace(i, '')

random.seed(choice)

# Add words to the board
for column in board:
    for tile in column:
        tile['word'] = random.choice(WORDS)

# Add colours
for i in range(18):
    coords = random_tile()
    
    if board[coords[0]][coords[1]]['colour'] == 'white':
        if 0 <= i <= 8:
            board[coords[0]][coords[1]]['colour'] = 'blue'
        
        elif 9 <= i <= 16:
            board[coords[0]][coords[1]]['colour'] = 'red'
        
        else:
            board[coords[0]][coords[1]]['colour'] = 'yellow'

# Choose to show screen for spymasters or the players
choice = userInput(
    question='Who is this?',
    options=['The Spymasters', 'The Players']
)
# Spymasters
if choice == 1:
    spymaster = True
else:
    spymaster =  False

# Gameplay loop
while True:
    # Check if game is won
    redRemaining = 0
    blueRemaining = 0

    for column in board:
        for tile in column:
            if tile['colour'] == 'red' and not tile['checked']:
                redRemaining += 1
            if tile['colour'] == 'blue' and not tile['checked']:
                blueRemaining += 1
            if tile['colour'] == 'yellow' and tile['checked']:
                clear()
                displayBoard(True)
                print('\nGAME END!\nSomeone guessed the yellow tile!')
                exit()

    if redRemaining == 0:
        clear()
        displayBoard(True)
        print('\nGAME END!\nThe red team guessed all their agents!')
        exit()
    if blueRemaining == 0:
        clear()
        displayBoard(True)
        print('\nGAME END!\nThe blue team guessed all their agents!')
        exit()

    # Choose to read rules or check tile
    choice = userInput(
        question=f'{displayBoard(spymaster=spymaster,returnBoard=True)}\n\nWhat would you like to do?',
        options=['Check Tile', 'Read Rules']
    )
    # Check Tile
    if choice == 1:
        # Enter X/Y Coordinate
        for i in range(2):
            while True:
                clear()
                displayBoard(spymaster)
                choice = input(f'\nEnter the {"Y" if i else "X"} coordinate (1-5):\n>> ')

                if choice.isdigit() and choice in '12345':
                    if not i:
                        yPos = int(choice)-1
                    else:
                        xPos = int(choice)-1

                    break

        board[xPos][yPos]['checked'] = not board[xPos][yPos]['checked']

    # Show Rules
    else:
        clear()
        input('''
CODENAMES

There are two teams, Red and Blue, and a 5x5 board of tiles where each tile has a random word on them. On each team, there is 1 Spymaster and any number of other
players. Each team's goal is to guess all of their words (agents) on the board. These agents are hidden for the players and only visible by the Spymasters.
The Spymasters take turns giving out clues for their team's players to guess agents with. The spymasters should be looking at one device, and the rest of the
players looking at another.

Examples of spymaster clues are: "COUNTRY: 2", "BUILDING: 3", and "FURNITURE: 0". The word should be related in any way to their agents. The number refers
to how many agents the clue is referring to. If the number is 2, the clue applies to two agents. The number can also be 0, which means the the clue does
not reffer to any of the team's agents.
NOTE: The clues given must not contain the name of ANY word on the board.

The spymaster's team is then allowed to check tiles to find their agents. They can guess as many as they want, but if they guess either an agent from the other team
or a civilian (a word which isn't an agent for either team). Once the team is done checking tiles, they may pass to allow the other team to recieve a clue from their
Spymaster.

There is also 1 Assassin on the board, coloured in yellow. If either team guesses this word, they automatically lose.

Have fun!

(Press ENTER to go back)''')