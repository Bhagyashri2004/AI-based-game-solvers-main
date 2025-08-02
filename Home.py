import tkinter as tk
from tkinter import ttk
import subprocess
import sys

class HomePage(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Game Development using AI based Algorithms")
        self.geometry("800x600")
        self.configure(bg="#2c3e50")  # Set a dark background color

        # Customize styles
        style = ttk.Style()
        style.configure('TLabel', background='#2c3e50', foreground='#ecf0f1', font=("Helvetica", 14))
        style.configure('TButton', font=("Helvetica", 12, "bold"), foreground="#2c3e50", background="#ecf0f1")
        style.map('TButton', background=[('active', '#3498db')], foreground=[('active', '#ffffff')])

        # Create a heading
        self.heading = ttk.Label(self, text="Game Development using AI based Algorithms", font=("Helvetica", 28, "bold"), background="#2c3e50", foreground="#ecf0f1")
        self.heading.grid(row=0, column=0, columnspan=3, pady=20, padx=20)

        # Load images for games
        self.tic_tac_toe_image = tk.PhotoImage(file="tic_tac_toe.png")
        self.sudoku_image = tk.PhotoImage(file="sudoku.png")
        self.eight_queen_image = tk.PhotoImage(file="8-queen_puzzle.png")

        # Create labels for images
        self.tic_tac_toe_label = ttk.Label(self, image=self.tic_tac_toe_image)
        self.tic_tac_toe_label.grid(row=1, column=0, padx=20, pady=20)
        self.sudoku_label = ttk.Label(self, image=self.sudoku_image)
        self.sudoku_label.grid(row=1, column=1, padx=20, pady=20)
        self.eight_queen_label = ttk.Label(self, image=self.eight_queen_image)
        self.eight_queen_label.grid(row=1, column=2, padx=20, pady=20)

        # Create play buttons
        ttk.Button(self, text="Play Tic Tac Toe", command=self.play_tic_tac_toe, style="TButton").grid(row=2, column=0, padx=20, pady=10)
        ttk.Button(self, text="Play Sudoku", command=self.play_sudoku, style="TButton").grid(row=2, column=1, padx=20, pady=10)
        ttk.Button(self, text="Play 8-Queen Puzzle", command=self.play_eight_queen, style="TButton").grid(row=2, column=2, padx=20, pady=10)

    def play_tic_tac_toe(self):
        # Function to launch Tic Tac Toe game
        subprocess.run([sys.executable, "TicTacToe.py"])

    def play_sudoku(self):
        # Function to launch Sudoku game
        subprocess.run([sys.executable, "sudoko5.py"])

    def play_eight_queen(self):
        # Function to launch 8-Queen Puzzle game
        subprocess.run([sys.executable, "8Queen1.py"])

if __name__ == "__main__":
    app = HomePage()
    app.mainloop()
