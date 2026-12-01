# Minesweeper (Python + Tkinter)

A classic Minesweeper game with a graphical board, written in Python with Tkinter and built with an object-oriented design. Choose the board size and the number of mines, then clear every safe cell without hitting a mine.

## Features

- Square board of any size you choose
- Random mine placement
- Each revealed cell shows how many mines touch it (8 directions)
- Empty cells open their neighbors automatically (recursive flood reveal)
- Right-click to place or remove a flag
- Win and game-over messages
- No external libraries, only the Python standard library

## Requirements

- Python 3.8 or newer
- Tkinter (included with the standard Python installer on Windows and macOS; on some Linux systems install `python3-tk`)

## How to run

```bash
python Main.py
```

The program asks for two numbers in the terminal:

```
Enter the size of the board: 10
Enter the number of bombs: 12
```

A window opens with a `size x size` grid. Keep the number of bombs smaller than the number of cells (`size * size`).

## How to play

| Action | Result |
|---|---|
| Left click on a cell | Reveal it |
| Right click on a cell | Flag it (yellow `F`), right click again to remove the flag |

- A number is the count of mines in the 8 cells around it.
- A red `B` is a mine. Reveal one and the game ends.
- Reveal every cell that is not a mine and you win.

## Project structure

| File | Role |
|---|---|
| `Main.py` | Entry point. Reads the board size and mine count and starts the window. |
| `MineSweeper.py` | The game class, plus the win and game-over dialogs. |
| `Board.py` | The board logic and UI: mine placement, neighbor counts, click handling, flood reveal, win check. |
| `Cell.py` | A single cell: mine flag, state and neighbor count. |
| `State.py` | An enum with the three cell states: hidden, revealed, flagged. |

## Design notes

- Each class has one job: `Cell` holds data, `Board` holds the game rules and the buttons, `MineSweeper` ties them together.
- Cell and board data are private attributes, exposed through getters and small methods.
- Revealing an empty cell calls `reveal_cells` recursively on its neighbors.

## Notes

- Built as a university Object-Oriented Programming project (Bar-Ilan University).
- The hidden-cell color uses `SystemButtonFace`, a Tkinter system color that exists on Windows. On other systems it may need a different color name.
