import os
import platform
import time
import random
import shutil

# --- Game Design ---
# ANSI color codes
GREEN = "\033[92m"
YELLOW = "\033[93m"
PURPLE = "\033[95m"
RESET = "\033[0m"

def play_sound(sound_file):
    """Play an audio file (cross-platform)"""
    if not os.path.exists(sound_file):
        print(f"[Audio file not found: {sound_file}]")
        return
    
    try:
        system = platform.system()
        
        if system == "Darwin":  # macOS
            os.system(f"afplay '{sound_file}' &")
        elif system == "Windows":
            os.system(f'start /min "" "{sound_file}"')
        elif system == "Linux":
            # Try multiple Linux audio players
            if os.system("which aplay > /dev/null 2>&1") == 0:
                os.system(f"aplay '{sound_file}' &")
            elif os.system("which paplay > /dev/null 2>&1") == 0:
                os.system(f"paplay '{sound_file}' &")
            elif os.system("which mpg123 > /dev/null 2>&1") == 0:
                os.system(f"mpg123 -q '{sound_file}' &")
            else:
                print("[No audio player found on Linux]")
        else:
            print(f"[Audio playback not supported on {system}]")
    except Exception as e:
        print(f"[Error playing sound: {e}]")

def get_terminal_width():
    try:
        return shutil.get_terminal_size().columns
    except:
        return 80


def center_text(text, width=None):
    if width is None:
        width = get_terminal_width()
    padding = (width - len(text)) // 2
    return " " * padding + text


def print_menu_title():
    width = get_terminal_width()
    print("\n")
    print(GREEN + center_text("GREYSKULL TIC TAC TOE", width) + RESET)
    print("\n")
    play_sound("fools.mp3")
    
    opening_taunts = [
        "Welcome, fool! Prepare to face Skeletor!",
        "You dare enter my domain? Let us begin!",
        "Another victim for Skeletor's amusement!",
        "Think you can defeat me? BWAHAHAHA!",
        "I shall crush you like the insect you are!"
    ]
    taunt = random.choice(opening_taunts)
    print(center_text(taunt, width))
    print("\n")


def print_board(board, human_symbol, skeletor_symbol):
    for i in range(3):
        row = []
        for j in range(3):
            idx = i * 3 + j
            cell = board[idx]
            
            if cell == " ":
                display = str(idx + 1)
            elif cell == human_symbol:
                display = YELLOW + cell + RESET
            else:
                display = PURPLE + cell + RESET
            
            row.append(display)
        print(" | ".join(row))
        if i < 2:
            print("-" * 9)


def print_big_winner(outcome):
    width = get_terminal_width()
    
    if outcome == "human":
        play_sound("cabbage.mp3")
        banner = [
            " #   # #   # #   #  ###  #   #     #   # ### #   #  ### ",
            " #   # #   # ## ##  #  # ##  #     #   #  #  ##  # #    ",
            " ##### #   # # # #  ###  # # #     # # #  #  # # #  ##  ",
            " #   # #   # #   #  #  # #  ##     # # #  #  #  ##    # ",
            " #   #  ###  #   #  #  # #   #      # #  ### #   #  ##  "
        ]
    elif outcome == "skeletor":
        play_sound("fools.mp3")
        banner = [
            "  ### #   # #### #     #### ##### ###  ###       #   # ### #   #  ### ",
            " #    #  #  #    #     #      #   #  # #  #      #   #  #  ##  # #    ",
            "  ##  ###   ###  #     ###    #   #  # ###       # # #  #  # # #  ##  ",
            "    # #  #  #    #     #      #   #  # #  #      # # #  #  #  ##    # ",
            " ###  #   # #### #### ####    #   ###  #  #       # #  ### #   #  ##  "
        ]
    else:
        banner = [
            " ##### ### ####      ####  ###  #   # #### ",
            "   #    #  #        #     #   # ## ##  #   ",
            "   #    #  ###      # ##  ##### # # #  ##  ",
            "   #    #  #        #  #  #   # #   #  #   ",
            "   #   ### ####      ###  #   # #   # #### "
        ]
    
    print("\n")
    for line in banner:
        print(center_text(line, width))
    print("\n")


def print_endgame_message(outcome):
    width = get_terminal_width()
    
    if outcome == "human":
        messages = [
            "NOOOO! This cannot be! A mere mortal has bested Skeletor!",
            "Curse you! Your victory is but a temporary setback!",
            "Impossible! I demand a rematch immediately!",
            "You may have won this battle, but the war is far from over!"
        ]
    elif outcome == "skeletor":
        messages = [
            "MWAHAHAHA! As I predicted, you were no match for Skeletor!",
            "Victory is mine! Kneel before the master of Tic-Tac-Toe!",
            "Did you truly believe you could defeat me? Pathetic!",
            "Another soul crushed beneath Skeletor's mighty intellect!"
        ]
    else:
        messages = [
            "A draw? Unacceptable! Skeletor accepts nothing less than total victory!",
            "This stalemate displeases me! We must settle this properly!",
            "Neither of us wins? Bah! This means nothing!",
            "A tie game? How utterly unsatisfying!"
        ]
    
    message = random.choice(messages)
    print(center_text(message, width))
    print("\n")

# --- Board Layout ---
def create_board():
    return [" "] * 9


# --- Moves ---

def available_moves(board):
    return [i for i in range(9) if board[i] == " "]


def is_valid_move(board, idx):
    return 0 <= idx <= 8 and board[idx] == " "


def apply_move(board, idx, symbol):
    board[idx] = symbol

# --- Human Moves ---
def get_human_move(board):
    while True:
        user_input = input("Enter your move (1-9) or q to quit: ").strip().lower()
        
        if user_input == "q":
            play_sound("coward.mp3")
            return None
        
        if not user_input.isdigit():
            play_sound("blunder.mp3")
            print("Invalid input. Please enter a number between 1-9.")
            continue
        
        move = int(user_input)
        
        if move < 1 or move > 9:
            play_sound("blunder.mp3")
            print("Invalid move. Please enter a number between 1-9.")
            continue
        
        idx = move - 1
        
        if not is_valid_move(board, idx):
            play_sound("idiots.mp3")
            print("That square is already occupied. Choose another.")
            continue
        
        return idx

# --- Computer Move ---
import random


def get_computer_move(board):
    moves = available_moves(board)
    return random.choice(moves)


# --- Choose Player ---
def choose_player_symbol():
    while True:
        choice = input("Choose X or O: ").strip().upper()
        
        if choice == "X":
            return ("X", "O")
        elif choice == "O":
            return ("O", "X")
        else:
            play_sound("blunder.mp3")
            print("Invalid choice. Please enter X or O.")

# --- Check for Tie Game ---
def check_winner(board):
    win_lines = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
        [0, 4, 8], [2, 4, 6]              # diagonals
    ]
    
    for line in win_lines:
        if board[line[0]] == board[line[1]] == board[line[2]] != " ":
            return board[line[0]]
    
    return None


def is_tie(board):
    play_sound("fleabag.mp3")
    return check_winner(board) is None and " " not in board


# --- Skeletor Prompts ---


def skeletor_taunt():
    taunts = [
        "Pathetic! You cannot defeat Skeletor!",
        "Foolish mortal! Your defeat is inevitable!",
        "Bah! Is that the best you can do?",
        "I am Skeletor! Master of Tic-Tac-Toe!",
        "Your feeble strategy amuses me!",
        "Tremble before my superior intellect!",
        "You dare challenge the Lord of Destruction?",
        "This game will be your undoing!",
        "Curse you and your pitiful moves!",
        "Soon victory shall be mine!"
    ]
    return random.choice(taunts)


def skeletor_endgame(outcome):
    if outcome == "win":
        play_sound("idiots.mp3")
        return "MWAHAHAHA! I have triumphed! Bow before Skeletor!"
    elif outcome == "lose":
        play_sound("fleabag.mp3")
        time.sleep(2)
        play_sound("getoutofmysight.mp3")
        return "NOOOO! This cannot be! I will have my revenge!"
    else:
        return "A draw?! Unacceptable! We shall battle again!"

# ---- Simulation Tests ----
def verify_winner(board, winner_symbol):
    """Verify that winner_symbol actually has 3-in-a-row"""
    win_lines = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]
    for line in win_lines:
        if board[line[0]] == board[line[1]] == board[line[2]] == winner_symbol:
            return True
    return False


def simulate_one_game():
    """Simulate one game with random moves for both players"""
    board = create_board()
    x_symbol = "X"
    o_symbol = "O"
    current_symbol = x_symbol
    
    move_count = 0
    max_moves = 9
    
    while move_count < max_moves:
        # Random move for current player
        moves = available_moves(board)
        
        if not moves:
            break
        
        move = random.choice(moves)
        
        # Assert: move must be valid
        assert is_valid_move(board, move), f"Invalid move selected: {move}"
        
        apply_move(board, move, current_symbol)
        move_count += 1
        
        # Check for winner
        winner = check_winner(board)
        if winner:
            # Assert: winner actually has 3-in-a-row
            assert verify_winner(board, winner), f"Winner {winner} doesn't have 3-in-a-row"
            return winner
        
        # Check for tie
        if is_tie(board):
            # Assert: board is full and no winner
            assert " " not in board, "Tie detected but board not full"
            assert check_winner(board) is None, "Tie detected but there's a winner"
            return "TIE"
        
        # Switch player
        current_symbol = o_symbol if current_symbol == x_symbol else x_symbol
    
    # Game should have terminated
    assert False, "Game didn't terminate after max moves"


def run_simulations(n=7):
    """Run n simulated games and report results"""
    print(f"\n{'='*60}")
    print(f"Running {n} automated game simulations...")
    print(f"{'='*60}\n")
    
    results = {"X": 0, "O": 0, "TIE": 0}
    failures = []
    
    for i in range(n):
        try:
            result = simulate_one_game()
            results[result] += 1
            print(f"Game {i+1}: {result}")
        except AssertionError as e:
            failures.append(f"Game {i+1}: {e}")
            print(f"Game {i+1}: FAILED - {e}")
        except Exception as e:
            failures.append(f"Game {i+1}: Unexpected error - {e}")
            print(f"Game {i+1}: ERROR - {e}")
    
    # Summary
    print(f"\n{'='*60}")
    print("SIMULATION SUMMARY")
    print(f"{'='*60}")
    print(f"Total games: {n}")
    print(f"X wins: {results['X']}")
    print(f"O wins: {results['O']}")
    print(f"Ties: {results['TIE']}")
    print(f"Failures: {len(failures)}")
    
    if failures:
        print(f"\n{'='*60}")
        print("FAILURES DETECTED:")
        print(f"{'='*60}")
        for failure in failures:
            print(f"  - {failure}")
    else:
        print("\n✓ All simulations passed!")
    
    print(f"{'='*60}\n")


# --- Main game --- 
def play_game():
    print_menu_title()
    while True:
        board = create_board()
        human_symbol, skeletor_symbol = choose_player_symbol()
        
        first = input("Do you want to go first? (y/n): ").strip().lower()
        human_turn = first == "y"
        
        while True:
            print_board(board, human_symbol, skeletor_symbol)
            
            if human_turn:
                print("Your turn!")
                move = get_human_move(board)
                if move is None:
                    print("Thanks for playing!")
                    return
                apply_move(board, move, human_symbol)
            else:
                print(f"Skeletor's turn...{skeletor_taunt()}")
                move = get_computer_move(board)
                apply_move(board, move, skeletor_symbol)
                print(f"Skeletor chose square {move + 1}")
            
            winner = check_winner(board)
            if winner:
                print_board(board, human_symbol, skeletor_symbol)
                if winner == human_symbol:
                    print_big_winner("human")
                    print_endgame_message("human")
                    print(skeletor_endgame("lose"))
                else:
                    print_big_winner("skeletor")
                    print_endgame_message("skeletor")
                    print(skeletor_endgame("win"))
                break
            
            if is_tie(board):
                print_board(board, human_symbol, skeletor_symbol)
                print_big_winner("tie")
                print_endgame_message("tie")
                print(skeletor_endgame("tie"))
                break
            
            human_turn = not human_turn
        
        width = get_terminal_width()
        prompt = center_text("Play again? (y/n): ", width)
        again = input(prompt).strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "simulate":
        run_simulations(7)
    else:
        play_game()

