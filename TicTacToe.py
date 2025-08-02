from tkinter import *
from tkinter import ttk
import tkinter.messagebox
import math

root = Tk()
root.title("Tic Tac Toe")

# Add Buttons
buttons = []
for i in range(3):
    row_buttons = []
    for j in range(3):
        button = ttk.Button(root, text=' ')
        button.grid(row=i, column=j, sticky='snew', ipadx=80, ipady=80)
        row_buttons.append(button)
    buttons.append(row_buttons)


def restart_button():
    for i in range(3):
        for j in range(3):
            buttons[i][j]['text'] = ' '
            buttons[i][j].config(state='enabled')


def disable_button():
    for i in range(3):
        for j in range(3):
            buttons[i][j].config(state='disabled')


def check_winner(board, player):
    for i in range(3):
        if board[i][0]['text'] == board[i][1]['text'] == board[i][2]['text'] == player:  # Check rows
            return True
        if board[0][i]['text'] == board[1][i]['text'] == board[2][i]['text'] == player:  # Check columns
            return True
    if board[0][0]['text'] == board[1][1]['text'] == board[2][2]['text'] == player or \
            board[0][2]['text'] == board[1][1]['text'] == board[2][0]['text'] == player:
        return True  # Check diagonals
    return False


def is_board_full(board):
    for row in board:
        for button in row:
            if button['text'] == ' ':
                return False
    return True


def minimax(board, depth, is_maximizing):
    if check_winner(board, 'O'):
        return 1
    elif check_winner(board, 'X'):
        return -1
    elif is_board_full(board):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j]['text'] == ' ':
                    board[i][j]['text'] = 'O'
                    score = minimax(board, depth + 1, False)
                    board[i][j]['text'] = ' '
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j]['text'] == ' ':
                    board[i][j]['text'] = 'X'
                    score = minimax(board, depth + 1, True)
                    board[i][j]['text'] = ' '
                    best_score = min(score, best_score)
        return best_score


def find_best_move(board):
    best_score = -math.inf
    best_move = (-1, -1)
    for i in range(3):
        for j in range(3):
            if board[i][j]['text'] == ' ':
                board[i][j]['text'] = 'O'
                score = minimax(board, 0, False)
                board[i][j]['text'] = ' '
                if score > best_score:
                    best_score = score
                    best_move = (i, j)
    return best_move


def button_click(row, col):
    global current_player

    if buttons[row][col]['text'] == ' ':
        buttons[row][col]['text'] = 'X'
        if check_winner(buttons, 'X'):
            tkinter.messagebox.showinfo("Tic Tac Toe", "Player wins!")
            disable_button()
        elif is_board_full(buttons):
            tkinter.messagebox.showinfo("Tic Tac Toe", "Match is Draw.")
            disable_button()
        else:
            root.after(1000, computer_move)


def computer_move():
    row, col = find_best_move(buttons)
    buttons[row][col]['text'] = 'O'
    if check_winner(buttons, 'O'):
        tkinter.messagebox.showinfo("Tic Tac Toe", "Computer wins!")
        disable_button()
    elif is_board_full(buttons):
        tkinter.messagebox.showinfo("Tic Tac Toe", "Match is Draw.")
        disable_button()


def restart_game():
    restart_button()
    global current_player
    current_player = 'X'


restart_button()
restart_btn = ttk.Button(root, text="Restart", command=restart_game)
restart_btn.grid(row=3, column=0, columnspan=3, sticky="nsew", pady=10)

for i in range(3):
    for j in range(3):
        buttons[i][j].config(command=lambda row=i, col=j: button_click(row, col))

root.mainloop()
