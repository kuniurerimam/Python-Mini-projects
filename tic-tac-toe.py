import random

# A function that gets the user input and returns it's lower case and confirm the user has chosen a valid option
# It returns the player's choice of either X or O, if the player has chosen True or False and the player's name
player_chosen = False

def get_input(player):
    player_choice= input(f"{player}, which will you be (X or O): ")
    player_choice= player_choice.lower()

    while player_choice!= "x" and player_choice!="o":
        print("Input either X or O")
        player_choice= input(f"{player}, which will you be (X or O): ").lower()

    player_chosen = True

    player_dict = [player_chosen,player_choice.upper()]

    return player_dict



# A function that asks the player to choose a position to play and updates the board with the player's choice
def play(player):

    valid_positions= ["A1","A2","A3","B1","B2","B3","C1","C2","C3"]
    filled_positions= []
    
    # Ask the player to choose a position to play
    User_play=input("Choose a position to play(e.g A1,B3,C2): ")
    User_play= User_play.upper()
    
    # check if the position is in valid_positions if it is valid then update the board with the player's choice(X or O)
    if User_play in valid_positions and User_play not in filled_positions:
        # Get the arguments for the update_board function and call the function to update the board with the player's choice(X or O)
        row= User_play[0]
        column= int(User_play[1])-1
        update_board(row,column,player)

        # add the position it to the filled position list
        filled_positions.append(User_play)
    else:
        print("Invalid position, please choose a valid position")
        play(player)



# A function that updates the board with the player's choice
def update_board(row, column, player):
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




# get the input for each player and check they don't chose thesame option
player1 = get_input("Player_1")
player2 = get_input("Player_2")
if player1[1] == player2[1]:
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
            play(player1[1])

            #Increment the number of plays and update the next player to play
            Number_of_plays+=1
            next_player = player2

        else:
            print(f"{player2[1]}'s turn")

            # call the play function
            play(player2[1])

            #Increment the number of plays and update the next player to play
            Number_of_plays+=1
            next_player = player1


  
            
