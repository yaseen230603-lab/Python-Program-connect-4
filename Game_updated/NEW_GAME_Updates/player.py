import random
import time

class Player:#The Player class is a base class for both human and computer players.
    def __init__(self, symbol, board):
        self.__symbol = symbol
        self._gboard = board

#self.__symbol: The symbol representing the player (e.g., 'X' or 'O').
#self._gboard: A reference to the game board object.

    def get_player_symbol(self):
        return self.__symbol

#Returns the player's symbol.

class HumanPlayer(Player):#he HumanPlayer class inherits from Player and represents a human player.
    def play(self):
        print(f"Player {self.get_player_symbol()} turn")
        while True:
            try:
                col = int(input("Please enter column no: "))
                if self._gboard.make_move(col, self.get_player_symbol()):
                    break
            except ValueError:
                print("Invalid column. Please try again.")

#Prompts the human player to enter a column number to make a move.
#Validates the input and ensures a valid move is made on the board.
#Repeats until a valid move is made.


class ComputerPlayer(Player):#The ComputerPlayer class inherits from Player and represents a computer-controlled player.
    def __init__(self, symbol, board, difficulty):
        super().__init__(symbol, board)
        self.difficulty = difficulty
        
#Initializes the computer player with a symbol, the game board, and a difficulty level.

    def play(self):
        time.sleep(2)  # Simulate thinking time
        if self.difficulty == '1':  # Easy
            self.random_move()
        elif self.difficulty == '2':  # Medium
            self.random_move()  # Implement smarter strategy here
        else:  # Hard
            self.random_move()  # Implement even smarter strategy here

#Simulates a delay to mimic thinking time.
#Chooses a move based on the difficulty level.
#Currently, all difficulty levels use the random_move method. Smarter strategies can be implemented for higher difficulties.

    def random_move(self):
        while True:
            col = random.randint(0, self._gboard.get_num_cols() - 1)
            if self._gboard.make_move(col, self.get_player_symbol()):
                break
#Selects a random column and attempts to make a move.
#Repeats until a valid move is made.