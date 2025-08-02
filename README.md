# Game Development using AI-Based Algorithms 🎮🧠

**Repository Name:** `AI-based-game-solvers`

A Python-based collection of classic puzzle games developed using AI-based algorithms like Backtracking and Minimax. This project was created to explore the intersection of artificial intelligence and game development.

## 🚀 Project Overview

This game suite demonstrates how AI algorithms can be used to solve or play well-known logic games. The following games are included:

- ♟️ **8-Queens Puzzle** – Solved using backtracking to place 8 queens on a chessboard without threatening each other.
- 🧩 **Sudoku Solver** – Automatically solves any valid Sudoku puzzle using backtracking.
- ❌⭕ **Tic-Tac-Toe** – Playable game with an intelligent AI opponent powered by the Minimax algorithm.

Each game is built with a graphical interface using Python’s `tkinter` library, making it interactive and user-friendly.

## 🧠 Features

- Interactive GUI for all games
- AI algorithm implementations:
  - Backtracking (Sudoku & 8-Queens)
  - Minimax (Tic-Tac-Toe)
- Clean and readable Python code
- Educational value for learning AI and game logic

## 🛠 Technologies Used

- **Python 3**
- **Tkinter** for GUI
- **Custom AI Algorithms** (Backtracking, Minimax)

## 📂 Project Structure

```
ai-based-game-solvers/
├── Home.py                 # Main menu/launcher
├── 8Queen1.py              # 8-Queens puzzle
├── sudoko5.py              # Sudoku GUI 
├── sudoku_alg.py           # Core algorithm for Sudoku
├── TicTacToe.py            # Tic-Tac-Toe with AI
├── *.png                   # Images used in GUIs
└── __pycache__/            # Compiled files (ignored in .gitignore)
```

## 📸 Screenshots

![8-Queens](./8-queen_puzzle.png)
![Sudoku](./sudoku.png)
![Tic-Tac-Toe](./tic_tac_toe.png)


## 📌 How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/AI-based-game-solvers.git
   cd AI-based-game-solvers
   ```
2. Run the launcher:
   ```bash
   python Home.py
   ```

