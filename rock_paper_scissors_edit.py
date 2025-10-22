"""
Rock Paper Scissors game with a graphical user interface using Tkinter.
The game allows players to click buttons to make their choice and
displays the results and scores in a window.
"""
import random
import tkinter as tk
from tkinter import ttk

class RockPaperScissorsGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.geometry("400x500")
        
        # Initialize scores
        self.player_score = 0
        self.computer_score = 0
        self.tie_score = 0
        
        # Create and configure main frame
        self.main_frame = ttk.Frame(root, padding="10")
        self.main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Create title label
        title_label = ttk.Label(self.main_frame, text="Rock Paper Scissors", 
                              font=('Helvetica', 12, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=10)
        
        # Create choice buttons
        self.create_choice_buttons()
        
        # Create labels for displaying results
        self.create_result_labels()
        # Create scoreboard label
        self.create_scoreboard_label()
        
        # Create reset button
        reset_button = ttk.Button(self.main_frame, text="Reset Game", 
                                command=self.reset_game)
        reset_button.grid(row=6, column=0, columnspan=3, pady=20)

    def create_choice_buttons(self):
        choices_frame = ttk.Frame(self.main_frame)
        choices_frame.grid(row=1, column=0, columnspan=3, pady=10)
        
        for i, choice in enumerate(['Rock', 'Paper', 'Scissors']):
            button = ttk.Button(choices_frame, text=choice,
                              command=lambda c=choice: self.play_round(c.lower()))
            button.grid(row=0, column=i, padx=5)

    def create_result_labels(self):
        # Player choice label
        self.player_choice_label = ttk.Label(self.main_frame, text="Your choice: -",
                                           font=('Helvetica', 12, 'bold'))
        self.player_choice_label.grid(row=2, column=0, columnspan=3, pady=5)
        
        # Computer choice label
        self.computer_choice_label = ttk.Label(self.main_frame, text="Computer choice: -",
                                             font=('Helvetica', 12, 'bold'))
        self.computer_choice_label.grid(row=3, column=0, columnspan=3, pady=5)
        
        # Round result label
        self.result_label = ttk.Label(self.main_frame, text="",
                                    font=('Helvetica', 12, 'bold'))
        self.result_label.grid(row=4, column=0, columnspan=3, pady=10)
        
        # Score label (deprecated, replaced by scoreboard)
        # self.score_label = ttk.Label(self.main_frame, 
        #                            text="Score - You: 0, Computer: 0",
        #                            font=('Helvetica', 11))
        # self.score_label.grid(row=5, column=0, columnspan=3, pady=10)

    def create_scoreboard_label(self):
        self.scoreboard_label = ttk.Label(
            self.main_frame,
            text="Scoreboard — You: 0, Computer: 0, Ties: 0",
            font=('Helvetica', 12, 'bold')
        )
        self.scoreboard_label.grid(row=5, column=0, columnspan=3, pady=10)

    def get_computer_choice(self):
        return random.choice(['rock', 'paper', 'scissors'])

    def determine_winner(self, player, computer):
        if player == computer:
            return 'tie'
        elif ((player == 'rock' and computer == 'scissors') or
              (player == 'paper' and computer == 'rock') or
              (player == 'scissors' and computer == 'paper')):
            return 'player'
        else:
            return 'computer'

    def play_round(self, player_choice):
        # Get computer's choice
        computer_choice = self.get_computer_choice()
        
        # Update choice labels
        self.player_choice_label.config(text=f"Your choice: {player_choice.capitalize()}")
        self.computer_choice_label.config(text=f"Computer choice: {computer_choice.capitalize()}")
        
        # Determine winner and update scores
        winner = self.determine_winner(player_choice, computer_choice)
        
        if winner == 'player':
            self.player_score += 1
            self.result_label.config(text="You win this round!", foreground="green")
        elif winner == 'computer':
            self.computer_score += 1
            self.result_label.config(text="Computer wins this round!", foreground="red")
        else:
            self.tie_score += 1
            self.result_label.config(text="It's a tie!", foreground="blue")
        # Update scoreboard label
        self.scoreboard_label.config(
            text=f"Scoreboard — You: {self.player_score}, Computer: {self.computer_score}, Ties: {self.tie_score}"
        )

    def reset_game(self):
        # Reset scores
        self.player_score = 0
        self.computer_score = 0
        self.tie_score = 0
        # Reset labels
        self.player_choice_label.config(text="Your choice: -")
        self.computer_choice_label.config(text="Computer choice: -")
        self.result_label.config(text="")
        self.scoreboard_label.config(text="Scoreboard — You: 0, Computer: 0, Ties: 0")

if __name__ == "__main__":
    root = tk.Tk()
    game = RockPaperScissorsGUI(root)
    root.mainloop()