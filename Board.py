import Cell as Cell
import random as rnd
import tkinter as tk
import MineSweeper
import State as State
class Board:
    def __init__(self, size, num_of_bombs, root):
        self.__root = root
        self.__size = size
        self.__board = [[Cell.Cell() for i in range(size)] for j in range(size)]
        self.__button_board = [[tk.Button(root, bd=1) for i in range(size)] for j in range(size)]
        self.__num_of_bombs = num_of_bombs
        for i in range(size):
            root.rowconfigure(i, weight=1)
            root.columnconfigure(i, weight=1)
    #this function returns how many bombs are neighbors of each cell
    def sum_neighbors_mines(self, r, c):
        num = 0
        directions = [1,0,-1]
        for dx in directions:
            for dy in directions:
                if dx == 0 and dy == 0:
                    continue
                if 0 <= r + dy < self.__size and 0 <= c + dx < self.__size and self.__board[r + dy][c + dx].get_is_mine():
                    num += 1
        return num
    def board_initialize(self):
        #the logic-theoretical board
        bombs_placed = 0
        while bombs_placed < self.__num_of_bombs:
            r = rnd.randint(0, self.__size-1)
            c = rnd.randint(0, self.__size-1)
            if not self.__board[r][c].get_is_mine():
                self.__board[r][c] = Cell.Cell(True)
                bombs_placed += 1
        for i in range(self.__size):
            for j in range(self.__size):
                self.__board[i][j].set_neighbors(self.sum_neighbors_mines(i,j))
        #the actual-visible-interactive board
        for i in range(self.__size):
            for j in range(self.__size):
                self.__button_board[i][j].grid(row = i, column = j, sticky="nsew",)
                self.__button_board[i][j].bind("<Button-1>", lambda event, r=i, c=j: self.cell_clicked(event, r, c))
                self.__button_board[i][j].bind("<Button-3>", lambda event, r=i, c=j: self.cell_clicked(event, r, c))

    #this function handles what happens if a cell is clicked
    def cell_clicked(self, event, r, c):
        if event.num == 1 and self.__board[r][c].get_state() != State.State.flagged :
            self.reveal_cells(r,c)
            if self.__board[r][c].get_is_mine() and self.__board[r][c].get_state() == State.State.revealed:
                return
        if event.num == 3:
            self.__board[r][c].flag()
            self.configure_cell(r,c)
        if self.win_check():
            MineSweeper.win(self.__root)
    #this function is in charge of revealing cells in case it should happen (including a recursive call if
    #the current cell is with zero bombs around it).
    def reveal_cells(self, r, c):
        if r < 0 or r >= self.__size or c < 0 or c >= self.__size:
            return
        current_cell = self.__board[r][c]

        if current_cell.get_state() != State.State.hidden:
            return

        current_cell.reveal()
        self.configure_cell(r,c)
        #if the current cell is not a bomb and there are no bombs around - reveal the neighbors cells.
        if current_cell.get_neighbors() == 0 and not current_cell.get_is_mine():
            directions = [1,0,-1]
            for dx in directions:
                for dy in directions:
                    if dx == 0 and dy == 0:
                        continue
                    self.reveal_cells(r + dy, c + dx)
    #this function handles the graphic changes of the cells
    def configure_cell(self, r, c):
        if self.__board[r][c].get_state() == State.State.flagged:
            self.__button_board[r][c].config(text="F", bg="yellow")
        elif self.__board[r][c].get_state() == State.State.revealed:
            self.__button_board[r][c].config(bg="white", state= "disabled",bd=1, padx=0, pady=0)
            if self.__board[r][c].get_is_mine():
                self.__button_board[r][c].config(text="B", bg="red")
                self.disable_board_on_loss()
            elif self.__board[r][c].get_neighbors() != 0:
                self.__button_board[r][c].config(text=self.__board[r][c].get_neighbors())
        elif self.__board[r][c].get_state() == State.State.hidden:
            self.__button_board[r][c].config(text="", bg="SystemButtonFace")
    #this function looks for sequences - if one is detected, it's a win!
    def win_check(self):
        for i in range(self.__size):
            for j in range(self.__size):
                if self.__board[i][j].get_state() != State.State.revealed:
                    if not self.__board[i][j].get_is_mine():
                        return False
        return True
    #this function "shut-down" the board in case the game is over
    def disable_board_on_loss(self):
        for i in range(self.__size):
            for j in range(self.__size):
                self.__button_board[i][j].unbind("<Button-1>")
                self.__button_board[i][j].unbind("<Button-3>")
        MineSweeper.game_over(self.__root)
