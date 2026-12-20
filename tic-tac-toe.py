import random

# A function that gets the user input and returns it's lower case and confirm the user has chosen a valid option
# It returns the player's choice of either X or O, if the player has chosen True or False and the player's name


def get_input(player):
    player_choice= input(f"{player}, which will you be (X or O): ")
    player_choice= player_choice.lower()

    while player_choice!= "x" and player_choice!="o":
        print("Input either X or O")
        player_choice= input(f"{player}, which will you be (X or O): ").lower()


    player_dict = [True,player_choice.upper()]

    return player_dict



# A function that asks the player to choose a position to play and updates the board with the player's choice
def play(player,filled_positions):

    valid_positions= ["A1","A2","A3","B1","B2","B3","C1","C2","C3"]
    while True:
        # Ask the player to choose a position to play
        User_play=input("Choose a position to play(e.g A1,B3,C2): ")
        User_play= User_play.strip().upper()

        # check if the position is not in valid_positions if it is not in valid then print the error massage
        if User_play not in valid_positions:
            print("Invalid position, please choose a valid position")
            

        # check if the position is already filled if it is filled then print the error massage
        elif User_play in filled_positions:
            print("This position has already been filled, please choose another position")

        #if the position is valid and not filled, update the board with the player's choice(X or O) and add the position to the filled position list  
        else:
            # Get the arguments for the update_board function and call the function to update the board with the player's choice(X or O)
            update_board(User_play,player)

            # add the position it to the filled position list
            filled_positions.append(User_play)

            break  # Exit the loop if the position is valid and has been filled
        



# A function that updates the board with the player's choice
def update_board(user_play, player):
    row= user_play[0]
    column= int(user_play[1])-1

    if row == "A":
        rowA[column] = player
    elif row == "B":
        rowB[column] = player
    elif row == "C":
        rowC[column] = player


    print(f"""\
    {'A1':^12}|{'A2':^12}|{'A3':^12}
    {rowA[0]:^12}|{rowA[1]:^12}|{rowA[2]:^12}
    ------------+------------+------------
    {'B1':^12}|{'B2':^12}|{'B3':^12}
    {rowB[0]:^12}|{rowB[1]:^12}|{rowB[2]:^12}
    ------------+------------+------------
    {'C1':^12}|{'C2':^12}|{'C3':^12}
    {rowC[0]:^12}|{rowC[1]:^12}|{rowC[2]:^12}
    """)


# Function to check if the player move was a winning move, if it is a winning move then print the winning message and exit the program
def Check_win(player):
    # Check for winning conditions
    winning_combinations = [
        [rowA[0], rowA[1], rowA[2]],  # Row A
        [rowB[0], rowB[1], rowB[2]],  # Row B
        [rowC[0], rowC[1], rowC[2]],  # Row C
        [rowA[0], rowB[0], rowC[0]],  # Column 1
        [rowA[1], rowB[1], rowC[1]],  # Column 2
        [rowA[2], rowB[2], rowC[2]],  # Column 3
        [rowA[0], rowB[1], rowC[2]],  # Diagonal \
        [rowA[2], rowB[1], rowC[0]]   # Diagonal /
    ]

    for combination in winning_combinations:
        if combination[0] == combination[1] == combination[2] != "":
            print("""
██╗    ██╗ ██╗ ███╗   ██╗ ███╗   ██╗ ███████╗ ██████╗ 
██║    ██║ ██║ ████╗  ██║ ████╗  ██║ ██╔════╝ ██╔══██╗
██║ █╗ ██║ ██║ ██╔██╗ ██║ ██╔██╗ ██║ █████╗   ██████╔╝
██║███╗██║ ██║ ██║╚██╗██║ ██║╚██╗██║ ██╔══╝   ██╔══██╗
╚███╔███╔╝ ██║ ██║ ╚████║ ██║ ╚████║ ███████╗ ██║  ██║
 ╚══╝╚══╝  ╚═╝ ╚═╝  ╚═══╝ ╚═╝  ╚═══╝ ╚══════╝ ╚═╝  ╚═╝""")
            print(f"Congratulations! {player} wins!")
            exit()  # Exit the program if a player wins
      



# get the input for each player and check they don't chose thesame option
player1 = get_input("Player_1")
player2 = get_input("Player_2")
while player1[1] == player2[1]:
    print("Both players cannot choose the same option, please choose again")
    player1 = get_input("Player_1")
    player2 = get_input("Player_2")




# if the user has chosen a valid option, then the game will start
if player1[0] and player2[0]:

    rowA=["","",""]
    rowB=["","",""]
    rowC=["","",""]
    


    print(f"""\
    {'A1':^12}|{'A2':^12}|{'A3':^12}
    {rowA[0]:^12}|{rowA[1]:^12}|{rowA[2]:^12}
    ------------+------------+------------
    {'B1':^12}|{'B2':^12}|{'B3':^12}
    {rowB[0]:^12}|{rowB[1]:^12}|{rowB[2]:^12}
    ------------+------------+------------
    {'C1':^12}|{'C2':^12}|{'C3':^12}
    {rowC[0]:^12}|{rowC[1]:^12}|{rowC[2]:^12}
    """)

    # Initialize a list to keep track of the filled positions on the board
    filled_positions= []

    # Initialize the number of total plays the players can play and the number of plays that te players have played
    total_plays= 9
    Number_of_plays=0
    
    # Initialize the value of who plays first, who playes next and who is the previous player
    Plays_first= [player1,player2]
    next_player = random.choice(Plays_first)
    previous_player = player1 if next_player == player2 else player2

    while Number_of_plays < total_plays:

        # use random to chose randomly which player will play first and then ask the player to choose a position to play
        if  next_player == player1:
            print(f"{player1[1]}'s turn")

            # call the play function
            play(player1[1], filled_positions)

            # Check if it was a winning move
            Check_win(player1[1])

            #Increment the number of plays and update the next player to play
            Number_of_plays+=1
            next_player = player2

        else:
            print(f"{player2[1]}'s turn")

            # call the play function
            play(player2[1], filled_positions)

            # Check if it was a winning move
            Check_win(player2[1])

            #Increment the number of plays and update the next player to play
            Number_of_plays+=1
            next_player = player1
    else:
        print("Game Over, it's a draw")
        print("""
    ██████╗  ██████╗   █████╗  ██╗    ██╗
     ██╔══██╗ ██╔══██╗ ██╔══██╗ ██║    ██║
     ██║  ██║ ██████╔╝ ███████║ ██║ █╗ ██║
     ██║  ██║ ██╔══██╗ ██╔══██║ ██║███╗██║
     ██████╔╝ ██║  ██║ ██║  ██║ ╚███╔███╔╝
     ╚═════╝  ╚═╝  ╚═╝ ╚═╝  ╚═╝  ╚══╝╚══╝""")
  
            
