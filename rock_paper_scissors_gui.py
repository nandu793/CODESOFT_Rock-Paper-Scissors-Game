import tkinter as tk
import random

# Initialize scores
user_score = 0
computer_score = 0

# Choices
choices = ["Rock", "Paper", "Scissors"]

# Function to determine the winner
def play(user_choice):
    global user_score, computer_score

    computer_choice = random.choice(choices)
    result = ""

    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (
        (user_choice == "Rock" and computer_choice == "Scissors") or
        (user_choice == "Paper" and computer_choice == "Rock") or
        (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        result = "You Win!"
        user_score += 1
    else:
        result = "Computer Wins!"
        computer_score += 1

    result_label.config(
        text=f"You chose: {user_choice}\nComputer chose: {computer_choice}\n{result}"
    )
    score_label.config(
        text=f"Your Score: {user_score} | Computer Score: {computer_score}"
    )

# GUI Setup
root = tk.Tk()
root.title("Rock-Paper-Scissors Game")
root.geometry("400x300")
root.config(bg="lightblue")

# Labels
title_label = tk.Label(root, text="Choose Rock, Paper or Scissors", font=("Arial", 14, "bold"), bg="lightblue")
title_label.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12), bg="lightblue")
result_label.pack(pady=10)

score_label = tk.Label(root, text="Your Score: 0 | Computer Score: 0", font=("Arial", 12), bg="lightblue")
score_label.pack(pady=10)

# Buttons
button_frame = tk.Frame(root, bg="lightblue")
button_frame.pack()

rock_btn = tk.Button(button_frame, text="Rock", width=10, command=lambda: play("Rock"))
rock_btn.grid(row=0, column=0, padx=10, pady=5)

paper_btn = tk.Button(button_frame, text="Paper", width=10, command=lambda: play("Paper"))
paper_btn.grid(row=0, column=1, padx=10, pady=5)

scissors_btn = tk.Button(button_frame, text="Scissors", width=10, command=lambda: play("Scissors"))
scissors_btn.grid(row=0, column=2, padx=10, pady=5)

# Run the application
root.mainloop()
