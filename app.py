import tkinter as tk
from tkinter import messagebox
import random

# Generate a random number
secret_number = random.randint(1, 100)
attempts = 0


def check_guess():
    global attempts

    guess = guess_entry.get()

    if not guess.isdigit():
        messagebox.showerror("Invalid Input", "Please enter a valid number.")
        return

    guess = int(guess)
    attempts += 1

    if guess < secret_number:
        result_label.config(text="⬆ Too Low!", fg="blue")
    elif guess > secret_number:
        result_label.config(text="⬇ Too High!", fg="red")
    else:
        messagebox.showinfo(
            "Congratulations!",
            f"You guessed the number in {attempts} attempts!"
        )
        reset_game()

    attempts_label.config(text=f"Attempts: {attempts}")
    guess_entry.delete(0, tk.END)


def reset_game():
    global secret_number, attempts
    secret_number = random.randint(1, 100)
    attempts = 0
    result_label.config(text="Guess a number between 1 and 100", fg="black")
    attempts_label.config(text="Attempts: 0")
    guess_entry.delete(0, tk.END)


# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("400x300")
root.resizable(False, False)
root.configure(bg="#f2f2f2")

title = tk.Label(
    root,
    text="🎯 Number Guessing Game",
    font=("Arial", 18, "bold"),
    bg="#f2f2f2"
)
title.pack(pady=15)

instruction = tk.Label(
    root,
    text="Guess a number between 1 and 100",
    font=("Arial", 11),
    bg="#f2f2f2"
)
instruction.pack()

guess_entry = tk.Entry(root, font=("Arial", 14), justify="center")
guess_entry.pack(pady=10)

guess_button = tk.Button(
    root,
    text="Check Guess",
    font=("Arial", 12),
    bg="#4CAF50",
    fg="white",
    width=15,
    command=check_guess
)
guess_button.pack()

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 13, "bold"),
    bg="#f2f2f2"
)
result_label.pack(pady=15)

attempts_label = tk.Label(
    root,
    text="Attempts: 0",
    font=("Arial", 11),
    bg="#f2f2f2"
)
attempts_label.pack()

reset_button = tk.Button(
    root,
    text="New Game",
    font=("Arial", 11),
    bg="#2196F3",
    fg="white",
    width=12,
    command=reset_game
)
reset_button.pack(pady=15)

root.mainloop()