from config import GameConfig
from models import Cell


class Engine:
    def __init__(self, game_config: GameConfig):
        self.game_config = game_config
        self.current = game_config.players[0]

    def drop(self, col: int) -> bool:
        if not 0 <= col < self.game_config.cols:
            return False

        for row in range(self.game_config.rows - 1, -1, -1):
            if self.game_config.board[row][col] == Cell.EMPTY:
                self.game_config.board[row][col] = self.current

                if self.check_win(row, col):
                    return True  # Win!

                self.switch_player()

                return False  # Valid move, game continues
                
        return False  # Column is full
    

    def switch_player(self):
        self.current = self.game_config.players[(self.game_config.players.index(self.current) + 1) % len(self.game_config.players)]
    
    def is_valid_move(self, col: int) -> bool:
        """Check if a move is valid without making it."""
        if not 0 <= col < self.game_config.cols:
            return False
        return self.game_config.board[0][col] == Cell.EMPTY

    def is_board_full(self) -> bool:
        """Check if the board is full (no valid moves available)."""
        for col in range(self.game_config.cols):
            if self.is_valid_move(col):
                return False
        return True

    def check_win(self, row, col) -> bool:
        color = self.game_config.board[row][col]
        if color == Cell.EMPTY:
            return False
        for dr, dc in ((1,0), (0,1), (1,1), (1,-1)):
            cnt = 1
            r, c = row + dr, col + dc
            while 0 <= r < self.game_config.rows and 0 <= c < self.game_config.cols and self.game_config.board[r][c] == color:
                cnt += 1; r += dr; c += dc
            r, c = row - dr, col - dc
            while 0 <= r < self.game_config.rows and 0 <= c < self.game_config.cols and self.game_config.board[r][c] == color:
                cnt += 1; r -= dr; c -= dc
            if cnt >= self.game_config.number_of_pieces_to_win:
                return True
        return False
