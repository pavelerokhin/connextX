"""
Screen management for Connect X game.
Handles different UI screens: greetings, gameplay, and conclusion, etc.
"""

import os
import platform
from typing import Optional
from engine import Engine
from models import Cell
from config import GameConfig

class Screens:
    """Manages different screens for the Connect 4 game."""
    
    def __init__(self, game_config: GameConfig):
        self.game_config = game_config
    
    def clear_screen(self):
        """Clear the terminal screen."""
        # Cross-platform screen clearing
        if platform.system() == 'Windows':
            os.system('cls')
        else:
            os.system('clear')

        
    def show_greetings(self, game_config: GameConfig):
        """Display the welcome/greetings screen."""
        self.clear_screen()
        print("🎮 Welcome to Connect X! 🎮")
        print(f"Get {game_config.number_of_pieces_to_win} in a row to win!")
        print(f"Number of players: {game_config.number_of_players}: {', '.join([player.value for player in game_config.players])}")

        print(f"Enter column number (0-{self.game_config.cols - 1}) to drop your piece.")
        print("Type 'quit' to exit.\n")
    
    def wait_for_start(self):
        """Wait for user to press any key to start the game."""
        i = input("Press any key to start the game...")
        if i.lower() in ['quit', 'exit', 'q']:
            raise KeyboardInterrupt
    
    def show_gameplay(self, game: Engine):
        """Display the gameplay screen with the current board."""
        self.clear_screen()
        print(f"Connect {game.game_config.number_of_pieces_to_win} Game\n")
        self.display_board(game.game_config.board)
    
    def show_conclusion(self, winner: Optional[Cell] = None, is_draw: bool = False):
        """Display the game conclusion screen."""
        if winner:
            print(f"\n🎉 {winner.value} WINS! 🎉")
            print("Congratulations!")
            return
        
        if is_draw:
            print(f"\n🤝 It's a DRAW! 🤝")
            print("No winner - the board is full!")
            return

        self.show_interrupt_message()
    
    def show_move_prompt(self, current_player: Cell) -> str:
        """Show prompt for player input and return the input."""
        max_col = self.game_config.cols - 1
        return input(f"\n{current_player.value} player, choose a column (0-{max_col}): ").strip()
    
    def show_invalid_move_message(self):
        """Show message for invalid moves."""
        print("❌ Invalid move! Column is full or out of bounds.")
    
    def show_continue_message(self, next_player: Cell):
        """Show message for valid moves that continue the game."""
        print(f"Good move! {next_player.value} player's turn next.")
    
    def show_input_error_message(self):
        """Show message for invalid input."""
        max_col = self.game_config.cols - 1
        print(f"❌ Please enter a valid number (0-{max_col}) or 'quit' to exit.")
    
    def show_error_message(self, error: str):
        """Show general error message."""
        print(f"❌ An error occurred: {error}")
    
    def show_interrupt_message(self):
        """Show message when game is interrupted."""
        self.clear_screen()
        print("\n\nSalam! 👋")

    def display_board(self, board: list[list[Cell]]):
        """Display the current game board."""
        # Print column numbers
        print("\u2009", end="")
        for col in range(self.game_config.cols):
            print(f"{col}\u2009", end="")
        print()
        
        # Print the board
        for row in range(self.game_config.rows):
            for col in range(self.game_config.cols):
                print(f"{board[row][col].value}", end="")
            print()