# gamegui.py
import tkinter as tk
from tkinter import messagebox
from gameboard import GameBoard
from player import HumanPlayer, ComputerPlayer
import time

#tkinter and messagebox: Modules for creating graphical user interfaces.
#GameBoard, HumanPlayer, and ComputerPlayer: Imported from other modules (presumably within the same project).
#time: Module for adding delays.

class GameGUI:#The GameGUI class handles the graphical interface for the game.
    def __init__(self, player1_symbol, player2_symbol, difficulty, rows=6, cols=7):
        self.mw = tk.Tk()
        self.gboard = GameBoard(rows, cols)
        if difficulty is None:  # Player vs Player
            self.players_lst = [HumanPlayer(player1_symbol, self.gboard), HumanPlayer(player2_symbol, self.gboard)]
        else:  # Player vs Computer
            self.players_lst = [HumanPlayer(player1_symbol, self.gboard), ComputerPlayer(player2_symbol, self.gboard, difficulty)]
        self.current_player_index = 0
        self.init_board()

#self.mw: The main window for the GUI.
#self.gboard: An instance of GameBoard representing the game board.
#self.players_lst: A list of players. Depending on the difficulty, it initializes either two human players or one human and one computer player.
#self.current_player_index: Tracks the current player.
#self.init_board(): Initializes the board in the GUI.


    def init_board(self):
        self.buttons_2d_list = [
            [tk.Button(self.mw, text=' ', width=10, height=3,
                       command=lambda x=i, y=j: self.clicked_btn(x, y))
             for j in range(self.gboard.get_num_cols())] for i in range(self.gboard.get_num_rows())]

        for i, row in enumerate(self.buttons_2d_list):
            for j, btn in enumerate(row):
                btn.grid(row=i, column=j)

#self.buttons_2d_list: A 2D list of buttons representing the board.
#Each button's command is set to call self.clicked_btn with the corresponding row and column indices.
#The buttons are arranged in a grid layout using grid.







#Retrieves the current player.
#Attempts to make a move on the board.
#pdates the button text to reflect the board's state.
#Checks if there's a winner or if the board is full.
#Switches to the next player.
#If the next player is a computer, it waits for 1 second and then calls self.computer_play.



    def clicked_btn(self, row, col):
        player = self.players_lst[self.current_player_index]
        if self.gboard.make_move(col, player.get_player_symbol()):
            self.update_button_text()
            if self.gboard.check_winner():
                messagebox.showinfo("Game Over", f"Player {player.get_player_symbol()} wins!")
                self.close_game()
                return
            elif self.gboard.is_board_full():
                messagebox.showinfo("Game Over", "It's a draw!")
                self.close_game()
                return
            self.switch_player()

            self.mw.update()  # Important to refresh the GUI before the computer plays
            if isinstance(self.players_lst[self.current_player_index], ComputerPlayer):
                time.sleep(1)  # Simulate thinking time
                self.computer_play()
                
    def computer_play(self):
        player = self.players_lst[self.current_player_index]
        player.play()  # Computer makes a move
        if self.mw.winfo_exists():  # Check if the main window still exists
            self.update_button_text()
            if self.gboard.check_winner():
                messagebox.showinfo("Game Over", f"Player {player.get_player_symbol()} wins!")
                self.close_game()
            elif self.gboard.is_board_full():
                messagebox.showinfo("Game Over", "It's a draw!")
                self.close_game()

#The computer player makes a move.
#Updates the button text.
#Checks for a winner or a draw.

    def update_button_text(self):
        current_board = self.gboard.get_board()
        for i, row in enumerate(self.buttons_2d_list):
            for j, btn in enumerate(row):
                btn.config(text=current_board[i][j])

#Updates the text on each button to match the current state of the game board.

    def switch_player(self):
        self.current_player_index = 1 - self.current_player_index

#Switches the current player index between 0 and 1.

    def close_game(self):
        if self.mw.winfo_exists():
            self.mw.destroy()

#Closes the main window if it exists.

    def run(self):
        self.mw.mainloop()
        
#Starts the main event loop for the GUI.

