import random
import tkinter as tk
from tkinter import messagebox

# ------------------ CONSTANTS ------------------

ROWS = 3
COLS = 3
START_BALANCE = 100

symbols_count = {
    "A": 2,
    "B": 4,
    "C": 6,
    "D": 8
}

symbols_value = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2
}

balance = START_BALANCE

# ------------------ SLOT LOGIC ------------------

def spin_slots():
    all_symbols = []
    for symbol, count in symbols_count.items():
        all_symbols.extend([symbol] * count)

    columns = []
    for _ in range(COLS):
        column = random.sample(all_symbols, ROWS)
        columns.append(column)

    return columns


def check_winnings(columns, bet):
    winnings = 0

    for row in range(ROWS):
        symbol = columns[0][row]
        for col in columns:
            if col[row] != symbol:
                break
        else:
            winnings += symbols_value[symbol] * bet

    return winnings


# ------------------ GUI FUNCTIONS ------------------

def spin():
    global balance

    try:
        bet = int(bet_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number")
        return

    if bet <= 0:
        messagebox.showerror("Error", "Bet must be greater than zero")
        return

    if bet > balance:
        messagebox.showerror("Error", "Not enough balance")
        return

    slots = spin_slots()

    # Display slot results
    for r in range(ROWS):
        for c in range(COLS):
            slot_labels[r][c].config(text=slots[c][r])

    winnings = check_winnings(slots, bet)
    balance = balance - bet + winnings

    balance_label.config(text=f"Balance: ${balance}")

    if winnings > 0:
        result_label.config(text=f"🎉 You won ${winnings}!", fg="green")
    else:
        result_label.config(text="😢 No win this time", fg="red")

    if balance <= 0:
        messagebox.showinfo("Game Over", "You ran out of money!")
        window.quit()


# ------------------ GUI SETUP ------------------
window = tk.Tk()
window.title("Slot Machine 🎰")
window.geometry("320x400")
window.resizable(False, False)

title_label = tk.Label(window, text="🎰 SLOT MACHINE 🎰", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

balance_label = tk.Label(window, text=f"Balance: ${balance}", font=("Arial", 14))
balance_label.pack(pady=5)

tk.Label(window, text="Enter Bet Amount").pack()
bet_entry = tk.Entry(window, justify="center", font=("Arial", 12))
bet_entry.pack(pady=5)

spin_button = tk.Button(
    window,
    text="SPIN 🎰",
    font=("Arial", 12, "bold"),
    width=15,
    command=spin
)
spin_button.pack(pady=10)

result_label = tk.Label(window, text="", font=("Arial", 12))
result_label.pack(pady=10)

# Slot Grid
grid_frame = tk.Frame(window)
grid_frame.pack(pady=10)

slot_labels = []
for r in range(ROWS):
    row_labels = []
    for c in range(COLS):
        lbl = tk.Label(
            grid_frame,
            text="?",
            font=("Arial", 20),
            width=3,
            height=1,
            relief="solid",
            borderwidth=2
        )
        lbl.grid(row=r, column=c, padx=5, pady=5)
        row_labels.append(lbl)
    slot_labels.append(row_labels)

window.mainloop()

