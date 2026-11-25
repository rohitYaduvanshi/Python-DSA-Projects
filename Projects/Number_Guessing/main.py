import random 

logo = r"""  _______               ___.                                                      .__                   ________                       
 \      \  __ __  _____\_ |__   ___________     ____  __ __   ____   ______ _____|__| ____    ____    /  _____/_____    _____   ____  
 /   |   \|  |  \/     \| __ \_/ __ \_  __ \   / ___\|  |  \_/ __ \ /  ___//  ___/  |/    \  / ___\  /   \  ___\__  \  /     \_/ __ \ 
/    |    \  |  /  Y Y  \ \_\ \  ___/|  | \/  / /_/  >  |  /\  ___/ \___ \ \___ \|  |   |  \/ /_/  > \    \_\  \/ __ \|  Y Y  \  ___/ 
\____|__  /____/|__|_|  /___  /\___  >__|     \___  /|____/  \___  >____  >____  >__|___|  /\___  /   \______  (____  /__|_|  /\___  >
        \/            \/    \/     \/        /_____/             \/     \/     \/        \//_____/           \/     \/      \/     \/ 

"""

def play_game():
    print(logo)
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a Number between 1 and 100.")
    secret_num = random.randint(1, 100)
    level = input("Choose a difficulty. Type 'Easy' or 'hard': ").lower()
    if level != 'easy' and level != 'hard':
        level = input("Invalid, Type 'easy' or 'hard': ").lower()
        

    if level == 'easy':
        attempts = 10
    else:
        attempts = 5
        
    while attempts > 0:
        print(f"You have {attempts} attempts remaining to guess the number: ")
        guess = int(input("Make a Guess bro: "))
        if guess == secret_num:
            print(f"Oh wow! You guessed it, Answer was {secret_num}:) ")
            break
        elif guess > secret_num:
            print("Too high")
            print("Guess Again.")
        elif guess < secret_num:
            print("Too low")
            print("Guess Again.")
        attempts -= 1
    else:
        print(f"You ran out of attempts. The number was {secret_num}")
        
play_game()