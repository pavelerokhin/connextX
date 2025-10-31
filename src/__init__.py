#!/usr/bin/env python3
"""
Connect X CLI Game
A simple command-line interface for playing Connect X.
"""

import sys
import os

# Add the current directory to the path so we can import our modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from engine import Engine, Cell
from models import GameConfig
from screens import Screens


def main():
    """Main game loop."""
    game_config = GameConfig()
    screens = Screens(game_config)
    screens.show_greetings()
    screens.wait_for_start()
    
    game = Engine(game_config)
    screens.show_gameplay(game)
    
    while True:
        try:
            # Get user input
            user_input = screens.show_move_prompt(game.current)
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                screens.show_conclusion()
                break
            
            # Convert to integer
            col = int(user_input)
            
            # Check if move is valid first
            if not game.is_valid_move(col):
                screens.show_invalid_move_message()
                continue
            
            # Try to drop the piece
            result = game.drop(col)
            
            # Display the updated board
            screens.show_gameplay(game)
            
            if result == True:
                # Game won! The current player is the winner
                # (drop() returns True before switching players)
                winner = game.current
                screens.show_conclusion(winner)
                break
            else:
                # Continue playing
                screens.show_continue_message(game.current)
                
        except ValueError:
            screens.show_input_error_message()
        except KeyboardInterrupt:
            screens.show_interrupt_message()
            break
        except Exception as e:
            screens.show_error_message(str(e))


if __name__ == "__main__":
    main()
