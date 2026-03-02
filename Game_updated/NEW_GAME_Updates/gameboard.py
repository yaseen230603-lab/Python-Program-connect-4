class GameBoard: #that models a game board for a game similar to Connect Four
    def __init__(self, num_rows=6, num_cols=7):#Initialization with specific number and rows default values are 6 and 7
        self.__space = ' '#is used to represent an empty space on the board.
        self.__num_rows = num_rows
        self.__num_cols = num_cols
        self.__board = [[self.__space] * self.__num_cols for _ in range(self.__num_rows)]#s a list of lists, where each sublist represents a row filled with empty spaces.

    def get_num_rows(self):
        return self.__num_rows

    def get_num_cols(self):
        return self.__num_cols

    def get_board(self):
        return self.__board
    
    #get_num_rows(), get_num_cols(), and get_board() methods return the number of rows, number of columns, and the current state of the board, respectively.

    def is_board_full(self):#This method checks if the board is completely filled.
        return all(self.__space not in row for row in self.__board)#It returns True if there are no empty spaces on the board, otherwise False.

    def make_move(self, col, symbol):
        for row in reversed(self.__board):
            if row[col] == self.__space:
                row[col] = symbol
                return True
        return False
    
    #This method places a symbol (e.g., 'X' or 'O') in the specified column.
#It starts from the bottom of the column and places the symbol in the first empty space.
#If a move is made successfully, it returns True. If the column is full, it returns False.

    def show_board_dynamic(self):
        for row in self.__board:
            print('|' + '|'.join(row) + '|')
        print('-' * (2 * self.__num_cols + 1))

#This method prints the current state of the board to the console.
#Each row is printed with columns separated by vertical bars ('|').
#A horizontal line is printed at the bottom for separation.

    def check_winner(self):
        return any(self.check_line(line) for line in self.generate_lines())

#This method checks if there is a winning line (4 consecutive symbols) on the board.
#It generates all possible lines (rows and columns) and checks each line.

    def generate_lines(self):
        lines = []
        lines.extend(self.__board)
        for col in range(self.__num_cols):
            lines.append([self.__board[row][col] for row in range(self.__num_rows)])
        return lines

#This method generates all possible lines on the board that need to be checked for a win.
#It includes all rows and columns but does not include diagonals.

    def check_line(self, line):
        count = 0
        last_char = None
        for char in line:
            if char == last_char and char != self.__space:
                count += 1
                if count == 4:
                    return True
            else:
                count = 1
                last_char = char
        return False

#This method checks if a line (row or column) contains a winning sequence of 4 consecutive identical symbols (non-empty).
#It iterates through each character in the line, counting consecutive symbols.
