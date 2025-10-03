import random
import os
import time


class SnakesAndLadders:
    def __init__(self):
        self.BOARD_SIZE = 100
        self.player1_position = 1
        self.player2_position = 1
        self.current_player = 1
        self.player1_name = "Player 1"
        self.player2_name = "Player 2"
        self.snakes = {}
        self.ladders = {}
        
        # Initialize snakes and ladders
        self.initialize_snakes_and_ladders()
    
    def initialize_snakes_and_ladders(self):
        """Initialize snakes (head -> tail) and ladders (bottom -> top)"""
        # Snakes
        self.snakes = {
            16: 6,
            47: 26,
            49: 11,
            56: 53,
            62: 19,
            64: 60,
            87: 24,
            93: 73,
            95: 75,
            98: 78
        }
        
        # Ladders
        self.ladders = {
            1: 38,
            4: 14,
            9: 21,
            21: 42,
            28: 84,
            36: 44,
            51: 67,
            71: 91,
            80: 100
        }
    
    def display_board(self):
        """Display the game board in a 10x10 grid format"""
        print("\n" + "=" * 60)
        print("                    SNAKES AND LADDERS BOARD")
        print("=" * 60)
        
        # Display board in a grid format (10x10)
        for row in range(10, 0, -1):
            print()
            for col in range(1, 11):
                if row % 2 == 0:
                    position = (row - 1) * 10 + col
                else:
                    position = (row - 1) * 10 + (11 - col)
                
                print(f"{position:3}", end="")
                
                # Mark snakes and ladders
                if position in self.snakes:
                    print("(S)", end="")
                elif position in self.ladders:
                    print("(L)", end="")
                else:
                    print("   ", end="")
                
                # Mark player positions
                if position == self.player1_position:
                    print("[P1]", end="")
                elif position == self.player2_position:
                    print("[P2]", end="")
                else:
                    print("    ", end="")
        
        print("\n\nLegend: (S) = Snake, (L) = Ladder, [P1] = Player 1, [P2] = Player 2")
        print("=" * 60)
    
    def roll_dice(self):
        """Roll a dice and return the result"""
        dice = random.randint(1, 6)
        print(f"Dice rolled: {dice}")
        return dice
    
    def move_player(self, steps):
        """Move the current player by the given number of steps"""
        if self.current_player == 1:
            self.player1_position += steps
            
            # Check for ladder
            if self.player1_position in self.ladders:
                print(f"🎯 {self.player1_name} found a ladder! Moving from "
                      f"{self.player1_position} to {self.ladders[self.player1_position]}")
                self.player1_position = self.ladders[self.player1_position]
            
            # Check for snake
            if self.player1_position in self.snakes:
                print(f"🐍 {self.player1_name} hit a snake! Moving from "
                      f"{self.player1_position} to {self.snakes[self.player1_position]}")
                self.player1_position = self.snakes[self.player1_position]
            
            # Ensure player doesn't go beyond 100
            if self.player1_position > 100:
                self.player1_position = 100 - (self.player1_position - 100)
            
            print(f"{self.player1_name} is now at position {self.player1_position}")
        
        else:
            self.player2_position += steps
            
            # Check for ladder
            if self.player2_position in self.ladders:
                print(f"🎯 {self.player2_name} found a ladder! Moving from "
                      f"{self.player2_position} to {self.ladders[self.player2_position]}")
                self.player2_position = self.ladders[self.player2_position]
            
            # Check for snake
            if self.player2_position in self.snakes:
                print(f"🐍 {self.player2_name} hit a snake! Moving from "
                      f"{self.player2_position} to {self.snakes[self.player2_position]}")
                self.player2_position = self.snakes[self.player2_position]
            
            # Ensure player doesn't go beyond 100
            if self.player2_position > 100:
                self.player2_position = 100 - (self.player2_position - 100)
            
            print(f"{self.player2_name} is now at position {self.player2_position}")
    
    def check_win(self):
        """Check if any player has won the game"""
        if self.player1_position == 100:
            print(f"\n🎉🎉🎉 {self.player1_name} WINS! 🎉🎉🎉\n")
            return True
        elif self.player2_position == 100:
            print(f"\n🎉🎉🎉 {self.player2_name} WINS! 🎉🎉🎉\n")
            return True
        return False
    
    def switch_player(self):
        """Switch to the other player"""
        self.current_player = 2 if self.current_player == 1 else 1
    
    def display_positions(self):
        """Display current positions of both players"""
        print("\nCurrent Positions:")
        print(f"{self.player1_name}: {self.player1_position}")
        print(f"{self.player2_name}: {self.player2_position}")
    
    def start_game(self):
        """Initialize the game and get player names"""
        print("\n" + "=" * 60)
        print("           Welcome to Snakes and Ladders Game!")
        print("=" * 60)
        
        self.player1_name = input("\nEnter Player 1 name: ").strip()
        if not self.player1_name:
            self.player1_name = "Player 1"
        
        self.player2_name = input("Enter Player 2 name: ").strip()
        if not self.player2_name:
            self.player2_name = "Player 2"
        
        print("\nGame Rules:")
        print("1. Players take turns rolling a dice")
        print("2. Move forward by the number shown on dice")
        print("3. Land on a ladder (L) - climb up!")
        print("4. Land on a snake (S) - slide down!")
        print("5. First to reach position 100 wins!")
        print("6. If you roll beyond 100, you bounce back!")
        
        input("\nPress Enter to start the game...")
    
    def clear_screen(self):
        """Clear the console screen"""
        # For Windows
        if os.name == 'nt':
            os.system('cls')
        # For Mac and Linux
        else:
            os.system('clear')
    
    def play(self):
        """Main game loop"""
        self.start_game()
        
        while True:
            self.clear_screen()
            
            self.display_board()
            self.display_positions()
            
            current_player_name = self.player1_name if self.current_player == 1 else self.player2_name
            input(f"\n{current_player_name}'s turn. Press Enter to roll dice...")
            
            dice_result = self.roll_dice()
            self.move_player(dice_result)
            
            if self.check_win():
                break
            
            self.switch_player()
            
            input("\nPress Enter to continue...")
        
        print("Thanks for playing! 🎮")
