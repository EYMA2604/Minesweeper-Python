from tkinter import messagebox
import Board

#static method - in charge of the Game over message
def game_over(root):
    messagebox.showinfo("Game Over!", "You hit a bomb!")
    root.destroy()

#static method - in charge of the Win message
def win(root):
    messagebox.showinfo("Congratulations!", "You won!")
    root.destroy()

#The Game class
class MineSweeper:
    def __init__(self, root, size, num_of_bombs):
        self.__board = Board.Board(size, num_of_bombs, root)
        self.__board.board_initialize()
