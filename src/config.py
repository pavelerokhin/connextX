from models import Cell

ROWS_DEFAULT = 6
MAX_ROWS = 10
MIN_ROWS = 4

COLS_DEFAULT = 7
MAX_COLS = 10
MIN_COLS = 4

NUMBER_OF_PLAYERS_DEFAULT = 2
MAX_NUMBER_OF_PLAYERS = 6
MIN_NUMBER_OF_PLAYERS = 2

NUMBER_OF_PIECES_TO_WIN_DEFAULT = 4
MAX_NUMBER_OF_PIECES_TO_WIN = 10
MIN_NUMBER_OF_PIECES_TO_WIN = 2


class GameConfig:
    def __init__(self, 
    rows: int = ROWS_DEFAULT,
    cols: int = COLS_DEFAULT,
    number_of_pieces_to_win: int = NUMBER_OF_PIECES_TO_WIN_DEFAULT,
    number_of_players: int = NUMBER_OF_PLAYERS_DEFAULT,
    ):

        if rows < MIN_ROWS:
            rows = MIN_ROWS
        if rows > MAX_ROWS:
            rows = MAX_ROWS

        if cols < MIN_COLS:
            cols = MIN_COLS
        if cols > MAX_COLS:
            cols = MAX_COLS
        
        if number_of_players < MIN_NUMBER_OF_PLAYERS:
            number_of_players = MIN_NUMBER_OF_PLAYERS
        if number_of_players > MAX_NUMBER_OF_PLAYERS:
            number_of_players = MAX_NUMBER_OF_PLAYERS
     
        if number_of_pieces_to_win < MIN_NUMBER_OF_PIECES_TO_WIN:
            number_of_pieces_to_win = MIN_NUMBER_OF_PIECES_TO_WIN
        if number_of_pieces_to_win > MAX_NUMBER_OF_PIECES_TO_WIN:
            number_of_pieces_to_win = MAX_NUMBER_OF_PIECES_TO_WIN

        self.rows = rows
        self.cols = cols
        self.number_of_pieces_to_win = number_of_pieces_to_win
        self.number_of_players = number_of_players

        self.players = [Cell.RED, Cell.YELLOW, Cell.GREEN, Cell.BLUE, Cell.PURPLE, Cell.ORANGE][:self.number_of_players]
        self.board = [[Cell.EMPTY for _ in range(cols)] for _ in range(rows)]