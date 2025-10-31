#!/usr/bin/env python3
"""
Connect X CLI Game
A simple command-line interface for playing Connect 4.
"""

import sys
import os

# Add the current directory to the path so we can import our modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from engine import Engine
from config import GameConfig
from screens import Screens


def main():
    """Main game loop."""
    # Read configuration from environment variables (set by Makefile)
    rows = int(os.getenv('ROWS', '0'))
    cols = int(os.getenv('COLS', '0'))
    number_of_players = int(os.getenv('PLAYERS', '0'))
    number_of_pieces_to_win = int(os.getenv('PIECES_TO_WIN', '0'))
    
    game_config = GameConfig(
        rows=rows,
        cols=cols,
        number_of_players=number_of_players,
        number_of_pieces_to_win=number_of_pieces_to_win
    )

    screens = Screens(game_config)
    screens.show_greetings(game_config)

    try:
        screens.wait_for_start()
    except KeyboardInterrupt:
        screens.show_interrupt_message()
        return
    
    engine = Engine(game_config)
    screens.show_gameplay(engine)
    
    while True:
        try:
            # Get user input
            user_input = screens.show_move_prompt(engine.current)
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                screens.show_conclusion()
                break
            
            # Convert to integer
            col = int(user_input)
            
            # Check if move is valid first
            if not engine.is_valid_move(col):
                # Check if board is full (draw) even with invalid move attempt
                if engine.is_board_full():
                    screens.show_gameplay(engine)
                    screens.show_conclusion(is_draw=True)
                    break
                screens.show_invalid_move_message()
                continue
            
            # Try to drop the piece
            result = engine.drop(col)
            
            # Display the updated board
            screens.show_gameplay(engine)
            
            if result == True:
                # Game won! The current player is the winner
                winner = engine.current
                screens.show_conclusion(winner)
                break
            
            # Check if board is full (draw)
            if engine.is_board_full():
                screens.show_conclusion(is_draw=True)  # No winner (draw)
                break
            
            # Continue playing
            screens.show_continue_message(engine.current)
                
        except ValueError:
            screens.show_input_error_message()
        except KeyboardInterrupt:
            screens.show_interrupt_message()
            break
        except Exception as e:
            screens.show_error_message(str(e))


if __name__ == "__main__":
    main()
