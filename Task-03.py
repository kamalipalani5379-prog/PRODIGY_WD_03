from tkinter import *
from tkinter import messagebox

# Create window
root = Tk()
root.title("Tic Tac Toe")
root.geometry("330x400")
root.resizable(False, False)

current_player = "X"
board = [""] * 9

# Winning combinations
win_combinations = [
    [0,1,2], [3,4,5], [6,7,8],
    [0,3,6], [1,4,7], [2,5,8],
    [0,4,8], [2,4,6]
]

status = Label(root, text="Player X's Turn", font=("Arial", 16))
status.pack(pady=10)

frame = Frame(root)
frame.pack()

buttons = []

def check_winner():
    for combo in win_combinations:
        a, b, c = combo
        if board[a] == board[b] == board[c] != "":
            return board[a]
    return None

def is_draw():
    return "" not in board

def button_click(index):
    global current_player

    if board[index] == "":
        board[index] = current_player
        buttons[index]["text"] = current_player

        winner = check_winner()

        if winner:
            messagebox.showinfo("Winner", f"Player {winner} Wins!")
            reset_game()
            return

        if is_draw():
            messagebox.showinfo("Draw", "Game Draw!")
            reset_game()
            return

        current_player = "O" if current_player == "X" else "X"
        status.config(text=f"Player {current_player}'s Turn")

def reset_game():
    global current_player, board

    current_player = "X"
    board = [""] * 9
    status.config(text="Player X's Turn")

    for btn in buttons:
        btn.config(text="")

# Create 3x3 buttons
for i in range(9):
    btn = Button(
        frame,
        text="",
        font=("Arial", 24),
        width=5,
        height=2,
        command=lambda i=i: button_click(i)
    )
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

restart_btn = Button(root, text="Restart Game", font=("Arial", 12), command=reset_game)
restart_btn.pack(pady=20)

root.mainloop()