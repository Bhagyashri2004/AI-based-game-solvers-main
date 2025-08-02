import tkinter as tk
from tkinter import messagebox


class EightQueensGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Eight Queens Game")
        self.board = [['.' for _ in range(8)] for _ in range(8)]
        self.placed_queens = 0
        self.create_widgets()

    def create_widgets(self):
        self.board_frame = tk.Frame(self.root)
        self.board_frame.pack()

        self.buttons = []
        for i in range(8):
            row_buttons = []
            for j in range(8):
                button = tk.Button(self.board_frame, text=self.board[i][j], width=10, height=4,
                                   command=lambda row=i, col=j: self.place_queen(row, col))
                button.grid(row=i, column=j, padx=1, pady=1)
                row_buttons.append(button)
            self.buttons.append(row_buttons)

        self.quit_button = tk.Button(self.root, text="Quit", command=self.root.destroy)
        self.quit_button.pack()

    def is_safe(self, row, col):
        # Check row
        for i in range(8):
            if self.board[row][i] == 'Q':
                return False

        # Check column
        for i in range(8):
            if self.board[i][col] == 'Q':
                return False

        # Check upper diagonal on left side
        for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
            if self.board[i][j] == 'Q':
                return False

        # Check upper diagonal on right side
        for i, j in zip(range(row, -1, -1), range(col, 8)):
            if self.board[i][j] == 'Q':
                return False

        return True

    def place_queen(self, row, col):
        if self.placed_queens == 8:
            messagebox.showinfo("Congratulations!", "You have already placed all 8 queens.")
            return

        if self.is_safe(row, col):
            self.board[row][col] = 'Q'
            self.buttons[row][col].config(text='Q', bg='lightgreen')
            self.placed_queens += 1
            if self.placed_queens == 8:
                messagebox.showinfo("Congratulations!", "You have placed all 8 queens successfully.")
        else:
            messagebox.showwarning("Cannot Place Queen", "Cannot place queen there! Try again.")


def main():
    root = tk.Tk()
    app = EightQueensGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
