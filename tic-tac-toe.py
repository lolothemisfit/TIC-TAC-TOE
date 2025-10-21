import sys
import random     

class Board :

    ROWS = ['A', 'B', 'C']
    COLS = ['1', '2', '3']


    WINNING_COMBOS = [

        #ROWS
        ['A1', 'A2', 'A3'],
        ['B1', 'B2', 'B3'],
        ['C1', 'C2', 'C3'],

        #COLUMNS
        ['A1', 'B1', 'C1'],
        ['A2', 'B2', 'C2'],
        ['A3', 'B3', 'C3'],

        #DIAGONALS
        ['A1', 'B2', 'C3'],
        ['A3', 'B2', 'C1'] 

    ]

    # initialize the board with empty cells
    def __init__(self) :
        self.POSITIONS = [r + c for r in Board.ROWS for c in Board.COLS]
        self.reset()

    # method to reset the board to its initial empty state
    def reset(self) :
        self.cells = {pos: ' ' for pos in self.POSITIONS}

    # method to display the current state of the board
    def display(self) :
        header = '   1   2   3'
        print(header)

        for r in Board.ROWS:
            row_cells = " | ".join(self.cells[r + c] for c in Board.COLS)
            print(f" {r}  {row_cells}")
            if r != Board.ROWS[-1]:
                print("   ---+---+---")

    # method to check if a move is valid
    def is_valid_move(self, pos):
        pos = pos.strip().upper()
        return pos in self.cells and self.cells[pos] == ' '

    
    # method to place a symbol on the board if the move is valid
    def make_move(self, pos, symbol):
        pos = pos.upper()
        if self.is_valid_move(pos):
            self.cells[pos] = symbol
            return True
        return False
    
    # get list of available moves
    def available_moves(self) :
        return [position for position, val in self.cells.items() if val == ' ']
    
    # check if the board is full
    def is_full(self) :
        return all(val != ' ' for val in self.cells.values())
    
    # check if a player has won
    def check_winner(self, symbol) :
        for combo in Board.WINNING_COMBOS:
            if all(self.cells[pos] == symbol for pos in combo):
                return True
        return False
    
    def check_draw(self) :
        return self.is_full() and not (self.check_winner('X') or self.check_winner('O'))
    
class Player :

    # initialize player with name, symbol, and type (human or computer)
    def __init__(self, name, symbol, is_human = True) :
        self.name = name
        self.symbol = symbol
        self.is_human = is_human


class Game :

    # initialize game with board, scoreboard, and players
    def __init__(self) :
        self.board = Board()
        self.scoreboard = {'X': 0, 'O': 0, 'Draws': 0}
        self.player_x = None
        self.player_o = None
        self.current_player = None

    # This method handles the welcome message and player setup
    def welcome_and_setup(self) :
        print("Welcome to Tic-Tac-Toe! \n")
        mode = ' '

        while mode not in ['1', '2']:
            print("Choose Mode:")
            print("1) Player vs Player")
            print("2) Player vs Computer")
            mode = input("Enter 1 or 2: ").strip()

        if mode == '1':
            p1_name = input("Enter Player 1 name (X): ").strip() or "Player 1"
            p2_name = input("Enter Player 2 name (O): ").strip() or "Player 2"
            self.player_x = Player(p1_name, 'X', is_human=True)
            self.player_o = Player(p2_name, 'O', is_human=True)
        else:
            p1_name = input("Enter your name (X): ").strip() or "Player 1"
            self.player_x = Player(p1_name, 'X', is_human=True)
            self.player_o = Player("Computer", 'O', is_human=False)

        self.current_player = self.player_x  # X starts

        print("\nBoard positions use rows A-C and columns 1-3 (e.g., A1, B2, C3).")
        print("Player 1: X    Player 2 / Computer: O\n")

    # This method switches the current player
    def turns(self):
        self.current_player = self.player_o if self.current_player == self.player_x else self.player_x

    # This method gets and validates human player input
    def get_human_move(self, player) :
        while True:
            pos = input(f"{player.name} ({player.symbol}), enter your move (e.g. A1):  ").strip().upper()
            if pos.lower() == "quit":
                print("GOODBYE!")
                sys.exit(0)
            if self.board.is_valid_move(pos) :
                return pos
            print("Invalid move. Make sure the position is on the board and not already taken.")
    
    # This method determines the computer's move using a variety of strategies
    def get_computer_move(self, comp_symbol):
        opponent_symbol = 'X' if comp_symbol == 'O' else 'O'
        moves = self.board.available_moves()
        if not moves:
            return None

        # 1) Win if possible
        for move in moves:
            self.board.cells[move] = comp_symbol
            if self.board.check_winner(comp_symbol):
                self.board.cells[move] = ' '
                return move
            self.board.cells[move] = ' '

        # 2) Block opponent
        for move in moves:
            self.board.cells[move] = opponent_symbol
            if self.board.check_winner(opponent_symbol):
                self.board.cells[move] = ' '
                return move
            self.board.cells[move] = ' '

        # 3) Take centre
        if 'B2' in moves:
            return 'B2'

        # 4) Prefer corners
        corners = [c for c in ['A1', 'A3', 'C1', 'C3'] if c in moves]
        if corners:
            return random.choice(corners)

        # 5) Otherwise random
        return random.choice(moves)

    
    # This method plays a single round of the game
    def play_round(self):
        self.board.reset()
        print("\nStarting new round!\n")
        self.board.display()

        while True:
            player = self.current_player
            print(f"\n{player.name}'s turn ({player.symbol})")

            # check if board is full before move
            if self.board.is_full():
                print("\nIt's a draw!")
                self.scoreboard["Draws"] += 1
                break

            # Get move
            if player.is_human:
                move = self.get_human_move(player)
            else:
                print(f"{player.name} ({player.symbol}) is thinking...")
                move = self.get_computer_move(player.symbol)
                if move is None:
                    print("\nNo moves left — it's a draw!")
                    self.scoreboard["Draws"] += 1
                    break
                print(f"{player.name} chooses {move}")

            # Make sure move is applied to board
            if self.board.make_move(move, player.symbol):
                print(f"Placed {player.symbol} at {move}")
            else:
                print("Invalid move attempt — trying again.")
                continue

            # Show the updated board after each player move
            self.board.display()

            # Check for a winner
            if self.board.check_winner(player.symbol):
                print(f"\n{player.name} ({player.symbol}) wins!")
                self.scoreboard[player.symbol] += 1
                break

            # Check for a draw
            if self.board.check_draw():
                print("\nIt's a draw!")
                self.scoreboard["Draws"] += 1
                break

            # Switch player and continue
            self.turns()


    # This method displays the current scoreboard
    def show_scoreboard(self):
        print("\nScoreboard:")
        print(f"Player X wins: {self.scoreboard['X']}")
        print(f"Player O wins: {self.scoreboard['O']}")
        print(f"Draws: {self.scoreboard['Draws']}")

    # This method asks players if they want to play again
    def replay(self) :
        while True:
            again = input("Do you want to play again? (y/n): ").strip().lower()
            if again in ['y', 'n', 'yes', 'no']:
                return again == 'y'
            print("Invalid input. Please enter 'y', 'n', yes or no.")
        return again.startswith('y')

    
    def run(self):
        self.welcome_and_setup()
        while True:
            self.play_round()
            self.show_scoreboard()
            if self.replay():
                # Keep same players, reset board and X always starts
                self.current_player = self.player_x
                continue
            else:
                print("Thanks for playing — goodbye!")
                break

if __name__ == "__main__" :
    game = Game()
    game.run()
