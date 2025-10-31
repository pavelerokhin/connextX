# Connect X Project Makefile

# Check if Python is available (try python3 first, then python)
PYTHON := $(shell which python3)
ifeq ($(PYTHON),)
    PYTHON := $(shell which python)
    ifeq ($(PYTHON),)
        $(error Python is not installed or not in PATH)
    endif
endif

# Game configuration variables (with defaults)
ROWS ?= 6
COLS ?= 7
PLAYERS ?= 2
PIECES_TO_WIN ?= 4

# Export variables for Python to access
export ROWS
export COLS
export PLAYERS
export PIECES_TO_WIN

# Test target
test:
	@echo "Running tests..."
	@echo "Using Python: $(PYTHON)"
	$(PYTHON) tests/test_engine.py

# Run the CLI game
run:
	@echo "Starting CLI game..."
	@echo "Using Python: $(PYTHON)"
	@echo "Configuration: ROWS=$(ROWS), COLS=$(COLS), PLAYERS=$(PLAYERS), PIECES_TO_WIN=$(PIECES_TO_WIN)"
	$(PYTHON) src/app.py

# Run the engine directly
play:
	@echo "Starting CLI game (engine)..."
	@echo "Using Python: $(PYTHON)"
	$(PYTHON) src/engine.py

# Help target
help:
	@echo "Help for Connect X CLI game"
	@echo "By default, the game will run with 2 players and 4 pieces to win"
	@echo "The game will run on the board 6 rows by 7 columns"
	@echo
	@echo "Available targets:"
	@echo "  test  - Run the test suite"
	@echo "  run   - Run the Connect X CLI game"
	@echo "  help  - Show this help message"
	@echo
	@echo "Configuration variables (use make run ROWS=8 COLS=9 PLAYERS=3 PIECES_TO_WIN=5):"
	@echo "  ROWS          - Number of rows (default: 6)"
	@echo "  COLS          - Number of columns (default: 7, max: 10)"
	@echo "  PLAYERS       - Number of players (default: 2, max: 6)"
	@echo "  PIECES_TO_WIN - Number of pieces in a row to win (default: 4)"
	@echo
	@echo "Examples:"
	@echo "  make run                          # Use defaults"
	@echo "  make run ROWS=8 COLS=10          # 8x10 board (max columns)"
	@echo "  make run PLAYERS=3 PIECES_TO_WIN=5  # 3 players, 5 to win"

.PHONY: test run play help
