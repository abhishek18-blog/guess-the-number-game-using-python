import tkinter as tk
from tkinter import messagebox
import random

# Global variables
scoreboard = []
chances = 5
player_name = ""
number = random.randint(1, 100)

# Colors and fonts
BG_COLOR = "#121212"
FG_COLOR = "#FFFFFF"
ACCENT_COLOR = "#1E88E5"
CORRECT_COLOR = "#43A047"
WRONG_COLOR = "#E53935"
FONT_TITLE = ("Segoe UI", 18, "bold")
FONT_TEXT = ("Segoe UI", 12)
FONT_INPUT = ("Segoe UI", 14)

# Function to check the player's guess
def check_guess():
    global chances, number
    try:
        guess = int(entry.get())

        # Range restriction
        if guess < 1 or guess > 100:
            messagebox.showwarning("⚠️ Out of Range", "Please enter a number between 1 and 100.")
            return

        if chances > 0:
            chances -= 1
            chances_label.config(text=f"🎯 Remaining chances: {chances}")

            # Correct guess
            if guess == number:
                score = chances
                add_to_scoreboard(player_name, score)
                messagebox.showinfo("🎉 Congratulations!", f"You guessed it right!\nYour score: {score}")
                show_rankings()
                ask_for_next_player()
                return

            # Smart hinting
            diff = abs(guess - number)
            if diff <= 5:
                hint = "You're close! The number is a bit higher." if guess < number else "You're close! The number is a bit lower."
            else:
                hint = "Too low!" if guess < number else "Too high!"

            messagebox.showinfo("Hint", hint)

        if chances == 0:
            score = 0
            add_to_scoreboard(player_name, score)
            messagebox.showinfo("Game Over", f"No chances left!\nThe number was: {number}")
            show_rankings()
            ask_for_next_player()

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number.")

# Add player to scoreboard (even if score is 0)
def add_to_scoreboard(name, score):
    scoreboard.append((name, score))
    scoreboard.sort(key=lambda x: x[1], reverse=True)

# Show top 5 rankings
def show_rankings():
    rankings_text.config(state=tk.NORMAL)
    rankings_text.delete(1.0, tk.END)
    if scoreboard:
        for i, (name, score) in enumerate(scoreboard[:5]):
            rankings_text.insert(tk.END, f"{i + 1}. {name} - Score: {score}\n")
    else:
        rankings_text.insert(tk.END, "No players yet.")
    rankings_text.config(state=tk.DISABLED)

# Ask for the next player
def ask_for_next_player():
    # Hide game UI
    label.pack_forget()
    entry.pack_forget()
    chances_label.pack_forget()
    check_button.pack_forget()
    reset_button.pack_forget()

    # Show name input UI
    name_entry.delete(0, tk.END)
    name_label.pack(pady=(20, 10))
    name_entry.pack()
    start_button.pack()

# Reset game state
def reset_game():
    global number, chances
    number = random.randint(1, 100)
    chances = 5
    entry.delete(0, tk.END)
    chances_label.config(text=f"🎯 Remaining chances: {chances}")

# Start game with player name
def start_game():
    global player_name
    name = name_entry.get().strip()
    if not name:
        messagebox.showerror("Input Required", "Please enter your name to start the game.")
        return

    player_name = name

    # Hide name input
    name_label.pack_forget()
    name_entry.pack_forget()
    start_button.pack_forget()

    # Show game UI
    label.pack(pady=(20, 5))
    entry.pack(pady=(0, 10))
    chances_label.pack()
    check_button.pack(pady=5)
    reset_button.pack(pady=5)
    show_rankings()
    reset_game()

# UI setup
window = tk.Tk()
window.title("🎮 Guess The Number")
window.geometry("460x650")
window.configure(bg=BG_COLOR)

# --- UI Elements ---

# Name input section
name_label = tk.Label(window, text="Enter your name to begin:", font=FONT_TITLE, fg=FG_COLOR, bg=BG_COLOR)
name_label.pack(pady=(40, 10))

name_entry = tk.Entry(window, font=FONT_INPUT, width=25, justify="center", bg="#2C2C2C", fg=FG_COLOR, insertbackground=FG_COLOR, bd=2, relief="flat")
name_entry.pack()

start_button = tk.Button(window, text="Start Game", font=FONT_TEXT, bg=CORRECT_COLOR, fg="white", width=15, height=2, relief="flat", command=start_game)
start_button.pack(pady=10)

# Game play section
label = tk.Label(window, text="Guess a number between 1 and 100", font=FONT_TEXT, fg=FG_COLOR, bg=BG_COLOR)
entry = tk.Entry(window, font=FONT_INPUT, width=10, justify="center", bg="#2C2C2C", fg=FG_COLOR, insertbackground=FG_COLOR, bd=2, relief="flat")
chances_label = tk.Label(window, text=f"🎯 Remaining chances: {chances}", font=FONT_TEXT, fg="#FFEB3B", bg=BG_COLOR)

check_button = tk.Button(window, text="Check Guess", font=FONT_TEXT, bg=ACCENT_COLOR, fg="white", width=15, height=2, relief="flat", command=check_guess)
reset_button = tk.Button(window, text="Reset Game", font=FONT_TEXT, bg=WRONG_COLOR, fg="white", width=15, height=2, relief="flat", command=reset_game)

# Scoreboard section
rankings_label = tk.Label(window, text="🏆 Top 5 Players", font=FONT_TITLE, bg=BG_COLOR, fg="#FFD700")
rankings_label.pack(pady=(20, 5))

rankings_text = tk.Text(window, height=7, width=35, font=FONT_TEXT, state=tk.DISABLED, bd=1, relief="flat", bg="#1E1E1E", fg=FG_COLOR)
rankings_text.pack()

# Run the app
window.mainloop()
