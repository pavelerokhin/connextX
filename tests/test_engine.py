import unittest
import sys
import os

# Add the src directory to the path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from models import Cell
from config import GameConfig
from engine import Engine as Connect4


class TestConnect4(unittest.TestCase):
    """Test cases for the Connect4 game engine."""
    
    def test_initialization(self):
        """Test that the game initializes correctly."""
        game = Connect4(GameConfig())
        
        # Check that board is empty
        for row in range(game.game_config.rows):
            for col in range(game.game_config.cols):
                assert game.game_config.board[row][col] == Cell.EMPTY
        
        # Check that current player is RED
        assert game.current == Cell.RED
    
    def test_drop_valid_column(self):
        """Test dropping a piece in a valid column."""
        game = Connect4(GameConfig())
        
        # Drop in column 0
        result = game.drop(0)
        
        # Should succeed and not win immediately
        assert result == False
        assert game.game_config.board[game.game_config.rows-1][0] == Cell.RED
        assert game.current == Cell.YELLOW  # Should switch to yellow
    
    def test_drop_invalid_column(self):
        """Test dropping in invalid columns."""
        game = Connect4(GameConfig())
        
        # Test negative column
        assert game.drop(-1) == False
        
        # Test column out of bounds
        assert game.drop(game.game_config.cols) == False
        assert game.drop(game.game_config.cols + 1) == False
    
    def test_drop_full_column(self):
        """Test dropping in a full column."""
        game = Connect4(GameConfig())
        
        # Fill column 0
        for _ in range(game.game_config.rows):
            game.drop(0)
        
        # Try to drop in full column
        assert game.drop(0) == False
    
    def test_vertical_win(self):
        """Test vertical win condition."""
        game = Connect4(GameConfig())
        
        # Drop 4 red pieces in column 0
        for i in range(3):
            game.drop(0)  # Red
            game.drop(1)  # Yellow
        
        # Drop the 4th red piece - should win
        result = game.drop(0)
        assert result == True
    
    def test_horizontal_win(self):
        """Test horizontal win condition."""
        game = Connect4(GameConfig())
        
        # Create horizontal win for red
        game.drop(0)  # Red
        game.drop(0)  # Yellow
        game.drop(1)  # Red
        game.drop(0)  # Yellow
        game.drop(2)  # Red
        game.drop(0)  # Yellow
        
        # Drop 4th red piece - should win horizontally
        result = game.drop(3)
        assert result == True
    
    
    def test_no_win_after_three(self):
        """Test that three in a row doesn't win."""
        game = Connect4(GameConfig())
        
        # Drop 3 red pieces in a row
        game.drop(0)  # Red
        game.drop(1)  # Yellow
        game.drop(0)  # Red
        game.drop(1)  # Yellow
        game.drop(0)  # Red
        
        # Should not win yet
        result = game.drop(1)  # Yellow
        assert result == False
    
    def test_alternating_players(self):
        """Test that players alternate correctly."""
        game = Connect4(GameConfig())
        
        # First move should be red
        assert game.current == Cell.RED
        game.drop(0)
        
        # Second move should be yellow
        assert game.current == Cell.YELLOW
        game.drop(0)
        
        # Third move should be red again
        assert game.current == Cell.RED
    
    def test_board_dimensions(self):
        """Test that board has correct dimensions."""
        game = Connect4(GameConfig())
        
        assert len(game.game_config.board) == game.game_config.rows
        assert len(game.game_config.board[0]) == game.game_config.cols
        
        # Check all rows have same number of columns
        for row in game.game_config.board:
            assert len(row) == game.game_config.cols
    
    def test_edge_case_win_detection(self):
        """Test win detection at board edges."""
        game = Connect4(GameConfig())
        
        # Test win at bottom edge
        for i in range(3):
            game.drop(i)
            game.drop(i)
        
        # This should create a horizontal win
        result = game.drop(3)
        assert result == True
    
    def test_multiple_drops_same_column(self):
        """Test multiple drops in the same column."""
        game = Connect4(GameConfig())
        
        # Drop multiple pieces in column 0
        for i in range(game.game_config.rows):
            result = game.drop(0)
            if i < game.game_config.rows - 1:
                assert result == False  # Should not win until 4 in a row
        
        # Board should be full in column 0
        for row in range(game.game_config.rows):
            assert game.game_config.board[row][0] != Cell.EMPTY

    def test_empty_no_win(self):
        """Test that empty cells don't trigger win detection."""
        game = Connect4(GameConfig())
        for r in range(game.game_config.rows):
            for c in range(game.game_config.cols):
                assert not game.check_win(r, c)

    def test_horizontal_middle(self):
        """Test horizontal win detection in the middle of the board."""
        game = Connect4(GameConfig())
        r = game.game_config.rows - 1
        coords = [(r, 2), (r, 3), (r, 4), (r, 5)]
        for row, col in coords:
            game.game_config.board[row][col] = Cell.RED
        assert game.check_win(r, 4)

    def test_horizontal_edges_left(self):
        """Test horizontal win detection at left edge."""
        game = Connect4(GameConfig())
        r = game.game_config.rows - 1
        coords = [(r, 0), (r, 1), (r, 2), (r, 3)]
        for row, col in coords:
            game.game_config.board[row][col] = Cell.RED
        assert game.check_win(r, 3)

    def test_horizontal_edges_right(self):
        """Test horizontal win detection at right edge."""
        game = Connect4(GameConfig())
        r = game.game_config.rows - 1
        coords = [(r, 3), (r, 4), (r, 5), (r, 6)]
        for row, col in coords:
            game.game_config.board[row][col] = Cell.YELLOW
        assert game.check_win(r, 6)

    def test_vertical_bottom_to_top(self):
        """Test vertical win detection from bottom to top."""
        game = Connect4(GameConfig())
        c = 0
        coords = [(game.game_config.rows - 1 - i, c) for i in range(4)]
        for row, col in coords:
            game.game_config.board[row][col] = Cell.RED
        assert game.check_win(game.game_config.rows - 4, c)

    def test_diag_down_right(self):
        """Test diagonal win detection (down-right direction)."""
        game = Connect4(GameConfig())
        start_r, start_c = game.game_config.rows - 4, 1  # fits ↘
        coords = [(start_r + i, start_c + i) for i in range(4)]
        for row, col in coords:
            game.game_config.board[row][col] = Cell.RED
        assert game.check_win(start_r + 2, start_c + 2)

    def test_diag_up_right(self):
        """Test diagonal win detection (up-right direction)."""
        game = Connect4(GameConfig())
        start_r, start_c = game.game_config.rows - 1, 0
        coords = [(start_r - i, start_c + i) for i in range(4)]  # ↗
        for row, col in coords:
            game.game_config.board[row][col] = Cell.YELLOW
        assert game.check_win(start_r - 1, start_c + 1)

    def test_more_than_four_still_win(self):
        """Test that more than four in a row still counts as a win."""
        game = Connect4(GameConfig())
        r = game.game_config.rows - 1
        coords = [(r, 1), (r, 2), (r, 3), (r, 4), (r, 5)]  # 5 in a row
        for row, col in coords:
            game.game_config.board[row][col] = Cell.RED
        assert game.check_win(r, 4)

    def test_interrupted_sequence_no_win(self):
        """Test that interrupted sequences don't count as wins."""
        game = Connect4(GameConfig())
        r = game.game_config.rows - 1
        # Set up interrupted sequence
        game.game_config.board[r][0] = Cell.RED
        game.game_config.board[r][1] = Cell.RED
        game.game_config.board[r][2] = Cell.YELLOW  # break
        game.game_config.board[r][3] = Cell.RED
        assert not game.check_win(r, 3)

    def test_non_involved_cell_no_win(self):
        """Test that checking non-involved cells doesn't trigger false wins."""
        game = Connect4(GameConfig())
        # make a horizontal win elsewhere
        r = game.game_config.rows - 1
        game.game_config.board[r][0] = Cell.RED
        game.game_config.board[r][1] = Cell.RED
        game.game_config.board[r][2] = Cell.RED
        game.game_config.board[r][3] = Cell.RED
        # call on an unrelated cell
        assert not game.check_win(r, 6)

    def test_boundary_pruning_vertical_top(self):
        """Test vertical win detection at top boundary."""
        game = Connect4(GameConfig())
        c = game.game_config.cols - 1
        coords = [(game.game_config.rows - 1 - i, c) for i in range(4)]
        for row, col in coords:
            game.game_config.board[row][col] = Cell.YELLOW
        assert game.check_win(game.game_config.rows - 4, c)

    def test_all_directions_win_detection(self):
        """Test win detection in all four directions."""
        directions = [(1, 0), (0, 1), (1, 1), (1, -1)]
        
        for dr, dc in directions:
            with self.subTest(direction=(dr, dc)):
                game = Connect4(GameConfig())
                # Choose starting position based on direction to ensure all coords are in bounds
                if dr == 1 and dc == -1:  # Down-left diagonal
                    start_r, start_c = 1, 4  # Start from right side
                else:
                    start_r, start_c = 1, 1  # Default position
                
                coords = [(start_r + i*dr, start_c + i*dc) for i in range(4)]
                for row, col in coords:
                    if 0 <= row < game.game_config.rows and 0 <= col < game.game_config.cols:
                        game.game_config.board[row][col] = Cell.RED
                assert game.check_win(start_r + 2*dr, start_c + 2*dc)


if __name__ == "__main__":
    unittest.main()
