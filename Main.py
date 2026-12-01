import tkinter as tk
import MineSweeper

if __name__ == "__main__":
    s = int(input("Enter the size of the board: "))
    b = int(input("Enter the number of bombs: "))
    root = tk.Tk()
    root.title("MineSweeper")
    game = MineSweeper.MineSweeper(root, s, b)
    root.mainloop()
