
import random
import time
import os
import threading

# --- Configuration ---
BOARD_SIZE = 4  # A 4x4 grid (16 cards, 8 pairs)
TIME_LIMIT = 60 # Time limit in seconds

# List of simple symbols for cards (ensure enough for the board size)
CARD_SYMBOLS = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 
                'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P']

# Global variables for game state and timing
board = []
revealed = []
game_over = False

def clear_screen():
    """Clears the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def initialize_board():
    """Create and shuffle the game board."""
    global board, revealed
    num_pairs = (BOARD_SIZE * BOARD_SIZE) // 2
    symbols = CARD_SYMBOLS[:num_pairs] * 2
    random.shuffle(symbols)
    
    board = []
    revealed = []
    for i in range(BOARD_SIZE):
        row = symbols[i*BOARD_SIZE:(i+1)*BOARD_SIZE]
        board.append(row)
        revealed.append([False] * BOARD_SIZE)

def display_board():
    """Display the current state of the game board."""
    clear_screen()
    print("  ", end="")
    for col in range(BOARD_SIZE):
        print(f" {col} ", end="")
    print("\n" + "---" * (BOARD_SIZE + 1))
    
    for r in range(BOARD_SIZE):
        print(f"{r} |", end="")
        for c in range(BOARD_SIZE):
            if revealed[r][c]:
                print(f" {board[r][c]} ", end="")
            else:
                print(" X ", end="") # Hidden card
        print("|")
    print("---" * (BOARD_SIZE + 1))

def get_player_choice(prompt):
    """Get a valid row/column choice from the player."""
    while True:
        try:
            choice = int(input(prompt))
            if 0 <= choice < BOARD_SIZE:
                return choice
            else:
                print(f"Invalid input. Enter a number between 0 and {BOARD_SIZE - 1}.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def handle_turn():
    """Handle the player's turn to flip two cards."""
    global game_over

    while True:
        # Get first card
        r1 = get_player_choice("Enter row for first card: ")
        c1 = get_player_choice("Enter column for first card: ")
        if revealed[r1][c1]:
            print("Card already revealed. Choose another.")
            continue
        
        revealed[r1][c1] = True
        display_board()

        # Get second card
        r2 = get_player_choice("Enter row for second card: ")
        c2 = get_player_choice("Enter column for second card: ")
        if revealed[r2][c2] or (r1 == r2 and c1 == c2):
            print("Invalid choice. Choose a different, unrevealed card.")
            revealed[r1][c1] = False # Flip the first one back for clarity
            time.sleep(1)
            display_board()
            continue
        
        revealed[r2][c2] = True
        display_board()

        # Check for match
        if board[r1][c1] == board[r2][c2]:
            print(f"Match found! Cards ({r1},{c1}) and ({r2},{c2}) remain face up.")
        else:
            print("No match. Cards will flip back in 2 seconds.")
            time.sleep(2) # Pause so the user can see
            revealed[r1][c1] = False
            revealed[r2][c2] = False
            display_board()
        
        break # Turn ends after check

def check_win():
    """Check if all cards have been matched."""
    for r in range(BOARD_SIZE):
        for c in range(BOARD_SIZE):
            if not revealed[r][c]:
                return False
    return True

def timer_finished():
    """Function called when the time limit is reached."""
    global game_over
    game_over = True
    print("\n\nTIME IS UP! Game over.")

def main():
    """Main game loop with timer."""
    global game_over
    initialize_board()
    
    # Set up the timer using threading.Timer
    timer = threading.Timer(TIME_LIMIT, timer_finished)
    timer.start()
    start_time = time.time()

    try:
        while not game_over:
            display_board()
            elapsed_time = int(time.time() - start_time)
            remaining_time = max(0, TIME_LIMIT - elapsed_time)
            print(f"Time Remaining: {remaining_time} seconds | Press Ctrl+C to exit manually")
            
            handle_turn()
            
            if check_win():
                game_over = True
                timer.cancel() # Stop the timer
                end_time = time.time()
                print(f"\nCONGRATULATIONS! You matched all pairs in {int(end_time - start_time)} seconds.")
                break
    except KeyboardInterrupt:
        print("\nGame exited by user.")
    finally:
        if timer.is_alive():
            timer.cancel() # Ensure the timer thread stops if game ends manually or wins
        print("Thanks for playing!")

if __name__ == "__main__":
    main()
