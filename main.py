import tkinter as tk
import math

# window create
root = tk.Tk()
root.title("Tic Tac Toe AI")

# game board list
board = [" " for i in range(9)]

# buttons list
btns = []

# check winner function
def check(p):
    win = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for w in win:
        if board[w[0]] == board[w[1]] == board[w[2]] == p:
            return True
    return False

# check draw
def draw():
    return " " not in board

# minimax algorithm
def minimax(ai):
    if check("O"):
        return 1
    if check("X"):
        return -1
    if draw():
        return 0

    if ai:
        best = -999
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                best = max(best, minimax(False))
                board[i] = " "
        return best
    else:
        best = 999
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                best = min(best, minimax(True))
                board[i] = " "
        return best

# ai move
def ai():
    best = -999
    move = 0

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "
            if score > best:
                best = score
                move = i

    board[move] = "O"
    btns[move].config(text="O")

# click function
def click(i):
    if board[i] == " ":
        board[i] = "X"
        btns[i].config(text="X")

        if check("X"):
            result.config(text="You Win")
            disable()
            return

        if draw():
            result.config(text="Draw")
            return

        ai()

        if check("O"):
            result.config(text="AI Wins")
            disable()
            return

        if draw():
            result.config(text="Draw")

# disable buttons
def disable():
    for b in btns:
        b.config(state="disabled")

# reset game
def reset():
    global board
    board = [" " for i in range(9)]
    result.config(text="")
    for b in btns:
        b.config(text=" ", state="normal")

# create buttons
for i in range(9):
    b = tk.Button(root, text=" ", width=5, height=2,
                  command=lambda i=i: click(i))
    b.grid(row=i//3, column=i%3)
    btns.append(b)

# result label
result = tk.Label(root, text="")
result.grid(row=3, column=0, columnspan=3)

# reset button
tk.Button(root, text="Play Again", command=reset).grid(row=4, column=0, columnspan=3)

root.mainloop()
       