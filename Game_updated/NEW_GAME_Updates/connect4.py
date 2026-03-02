# connect.py
from gameboard import GameBoard
from player import HumanPlayer, ComputerPlayer
from gamegui import GameGUI

#Imports the GameBoard, HumanPlayer, ComputerPlayer, and GameGUI classes from their respective modules.

def get_grid_size():
    while True:
        try:
            rows = int(input("Enter the number of rows for the grid (6-10): "))
            cols = int(input("Enter the number of columns for the grid (7-10): "))
            if 6 <= rows <= 10 and 7 <= cols <= 10:
                return rows, cols
            else:
                print("Rows must be between 6 and 10, and columns must be between 7 and 10.")
        except ValueError:
            print("Please enter valid integers for rows and columns.")

#Prompts the user to input the number of rows and columns for the game grid.
#Ensures that the inputs are integers within the specified range.

def select_symbol():
    while True:
        symbol = input("Choose your symbol (X or O): ").upper()
        if symbol in ['X', 'O']:
            return symbol
        print("Invalid input. Please choose 'X' or 'O'.")

#Prompts the user to choose a symbol ('X' or 'O').

def get_opponent_symbol(player_symbol):
    return 'O' if player_symbol == 'X' else 'X'

#Returns the opposite symbol of the given player symbol.

def select_difficulty():
    while True:
        print("Select difficulty:")
        print("1. Easy")
        print("2. Medium")
        print("3. Hard")
        choice = input("Enter your choice: ")
        if choice in ['1', '2', '3']:
            return choice
        print("Invalid choice. Please try again.")

#Prompts the user to select a difficulty level for the computer player.

def select_opponent():
    while True:
        print("Select opponent:")
        print("1. Play with another player")
        print("2. Play with computer")
        choice = input("Enter your choice: ")
        if choice in ['1', '2']:
            return choice
        print("Invalid choice. Please try again.")

#Prompts the user to choose between playing against another player or the computer.

def select_interface():
    while True:
        print("Select interface:")
        print("1. Console")
        print("2. GUI")
        choice = input("Enter your choice: ")
        if choice in ['1', '2']:
            return choice
        print("Invalid choice. Please try again.")

#Prompts the user to choose between a console-based or GUI-based game interface.

def main():
    opponent = select_opponent()#Determines if the game will be Player vs Player or Player vs Computer.
    interface = select_interface()#Determines if the game will be played in the console or using a GUI.
    rows, cols = get_grid_size()#Gets the number of rows and columns for the game grid.

    if opponent == '1':  # Player vs Player
        player1_symbol = select_symbol()
        player2_symbol = get_opponent_symbol(player1_symbol)
    else:  # Player vs Computer
        player_symbol = select_symbol()
        computer_symbol = get_opponent_symbol(player_symbol)
        difficulty = select_difficulty()

#For Player vs Player, both players select their symbols.
#For Player vs Computer, the player selects their symbol and the computer gets the opposite symbol. The difficulty level is also selected.

    if interface == '1':  # Console game
        gboard = GameBoard(rows, cols)
        if opponent == '1':
            p1 = HumanPlayer(player1_symbol, gboard)
            p2 = HumanPlayer(player2_symbol, gboard)
        else:
            p1 = HumanPlayer(player_symbol, gboard)
            p2 = ComputerPlayer(computer_symbol, gboard, difficulty)

        players_lst = (p1, p2)
        current_player_index = 0

        gboard.show_board_dynamic()

        while True:
            current_player = players_lst[current_player_index]
            current_player.play()
            gboard.show_board_dynamic()

            if gboard.check_winner():
                print(f"Player {current_player.get_player_symbol()} wins!")
                break
            if gboard.is_board_full():
                print("The board is full. It's a draw!")
                break

#Initializes the game board and players.
#Alternates turns between players.
#Displays the board after each move.
#Checks for a winner or draw after each move.


            current_player_index = 1 - current_player_index
    else:  # GUI game
        if opponent == '1':
            gui = GameGUI(player1_symbol, player2_symbol, None, rows, cols)
        else:
            gui = GameGUI(player_symbol, computer_symbol, difficulty, rows, cols)
        gui.run()
#Initializes the GUI for the game.
#Runs the GUI main loop.
if __name__ == "__main__":
    print("Welcome to Connect4!")
    main()
