import random
from colorama import Fore, Style, init
init(autoreset=True)
#------------------------------INTERFACE--------------------------------------------------------
def show_title():
    print("\033[1m"+Fore.WHITE + "WELCOME TO THE NUMBER GUESSING GAME!" + Style.BRIGHT)
    print("-" * 40)
    print(Style.RESET_ALL)
def show_menu():
    print(Fore.CYAN + "Menu:")
    print("1. Rules")
    print("2. Start Game")
    print("3. Exit")
def show_rules():
    print(Fore.YELLOW + "Rules of the Game:")
    print("1. The computer will generate a random number between 1 and 100.")
    print("2. You need to guess the number.")
    print("3. After each guess, you'll be told if your guess is too high, too low, or correct.")
    print("4. Try to guess the number in as few attempts as possible!")
#----------------------------GAME LOGIC------------------------------------------------------
def number_guessing_game():
    number_to_guess = random.randint(1, 100)
    attempts = 0
    print(Fore.YELLOW + "I'm thinking of a number between 1 and 100. Can you guess it? ")
    
    while True:
        user_input = input(Fore.WHITE + "Enter your guess (or type 'exit' to quit): ")
        if user_input.lower() == 'exit':
            print(Fore.MAGENTA + "Thanks for playing!")
            break
        
        try:
            user_guess = int(user_input)
            attempts += 1
            
            if user_guess < number_to_guess:
                print(Fore.RED + "Too low!😔 Try again.")
            elif user_guess > number_to_guess:
                print(Fore.RED + "Too high!😲 Try again.")
            else:
                print(Fore.GREEN + f"Congratulations!🎉👏 You've guessed the number {number_to_guess} in {attempts} attempts.")
                break
        except ValueError:
            print(Fore.RED + "Please enter a valid number.")
# ------------------------------MAIN PROGRAM------------------------------------------------------
while True:
    show_title()
    show_menu()
    choice = input(Fore.WHITE + "Enter your choice (1-3): ")
        
    if choice == '1':
         show_rules()
         input(Fore.CYAN + "Press Enter to return to menu..\n")
    elif choice == '2':
        number_guessing_game()
        input(Fore.CYAN + "Press Enter to return to  menu...\n")
    elif choice == '3':
        print(Fore.MAGENTA + "Thanks for playing! Goodbye!")
        break
    else:
        print(Fore.RED + "Invalid choice. Please select a valid option.")

