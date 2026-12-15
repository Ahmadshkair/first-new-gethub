# Tic-Tac-Toe (איקס עיגול) — Terminal Game in Python

A Tic-Tac-Toe game that runs in the terminal. All game messages are in Hebrew.

## Game Modes

When the game starts, choose a mode:

- **1 — Two players:** two people play on the same computer. X always goes first.
- **2 — Against the computer:** you choose to play as X or O. X always goes first, so if you pick O, the computer starts.

## How to Play

The board shows the numbers 1 to 9 in the empty cells:

```
  1 | 2 | 3
 ---+---+---
  4 | 5 | 6
 ---+---+---
  7 | 8 | 9
```

On your turn, type the number of the cell where you want to put your mark.
If the cell is taken or the input is not a number from 1 to 9, the game asks again.

The first player to get 3 marks in a row (across, down, or diagonal) wins.
If all 9 cells are full and nobody wins, the game ends in a draw.

After each game, the game asks if you want to play again. Type `כ` or `y` for yes. Anything else exits.

## How the Computer Plays

The computer chooses its move in this order:

1. If it can win now, it takes the winning cell.
2. If you are about to win, it blocks you.
3. Otherwise it takes the center, then a corner, then a side cell.

## Requirements

- Python 3 (no extra libraries needed)

## How to Run

Open a terminal in the project folder and run:

```
python "new tiatactoe.py"
```

The quotes are needed because the file name has a space in it.