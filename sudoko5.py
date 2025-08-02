import tkinter as tk
from tkinter import messagebox
from sudoku_alg import valid, find_empty

class SudokuGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Game")
        
        self.board = [
            [0, 0, 0, 0, 0, 0, 3, 0, 0],
            [0, 8, 0, 0, 0, 7, 0, 9, 0],
            [6, 0, 2, 0, 0, 0, 5, 0, 0],
            [0, 7, 0, 0, 6, 0, 0, 0, 0],
            [0, 0, 0, 9, 0, 1, 0, 0, 0],
            [0, 0, 0, 0, 2, 0, 0, 4, 0],
            [0, 0, 5, 0, 0, 0, 6, 0, 3],
            [0, 9, 0, 4, 0, 0, 0, 7, 0],
            [0, 0, 6, 0, 0, 0, 0, 0, 0]
        ]
        self.original_board = [row[:] for row in self.board]
        
        self.create_widgets()
    
    def create_widgets(self):
        self.frame = tk.Frame(self.root)
        self.frame.pack(padx=100, pady=100)
        
        self.cells = [[None for _ in range(9)] for _ in range(9)]
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    self.cells[i][j] = tk.Entry(self.frame, width=3, font=('Arial', 16))
                else:
                    self.cells[i][j] = tk.Label(self.frame, text=str(self.board[i][j]), font=('Arial', 16))
                self.cells[i][j].grid(row=i, column=j, padx=1, pady=1)
        
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    self.cells[i][j].bind('<KeyRelease>', lambda event, row=i, col=j: self.check_input(row, col))
    
    def check_input(self, row, col):
        value = self.cells[row][col].get()
        if not value.isdigit():
            self.cells[row][col].delete(0, tk.END)
            messagebox.showerror("Invalid Input", "Please enter a valid digit (1-9)")
            return
        
        value = int(value)
        if value < 1 or value > 9:
            self.cells[row][col].delete(0, tk.END)
            messagebox.showerror("Invalid Input", "Please enter a valid digit (1-9)")
            return
        
        self.board[row][col] = value
        if not self.is_valid_move(row, col, value):
            self.cells[row][col].delete(0, tk.END)
            messagebox.showerror("Invalid Move", "This move is not allowed in Sudoku")
            self.board[row][col] = 0
        else:
            self.cells[row][col].config(text=str(value))
        
        if self.is_board_complete():
            messagebox.showinfo("Congratulations", "You have completed the Sudoku puzzle!")
    
    def is_valid_move(self, row, col, num):
        # Check row
        for j in range(9):
            if j != col and self.board[row][j] == num:
                return False

        # Check column
        for i in range(9):
            if i != row and self.board[i][col] == num:
                return False

        return True

    def is_board_complete(self):
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    return False
        return True

# Create the Tkinter application
root = tk.Tk()
app = SudokuGame(root)
root.mainloop()
