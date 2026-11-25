import random

logo = '''          _       _     _          _              _       _    _            _      
        / /\    / /\  /\ \       /\ \           / /\    / /\ /\ \         /\ \    
       / / /   / / /  \ \ \     /  \ \         / / /   / / //  \ \       /  \ \   
      / /_/   / / /   /\ \_\   / /\ \_\       / /_/   / / // /\ \ \     / /\ \ \  
     / /\ \__/ / /   / /\/_/  / / /\/_/      / /\ \__/ / // / /\ \_\   / / /\ \_\ 
    / /\ \___\/ /   / / /    / / / ______   / /\ \___\/ // /_/_ \/_/  / / /_/ / / 
   / / /\/___/ /   / / /    / / / /\_____\ / / /\/___/ // /____/\    / / /__\/ /  
  / / /   / / /   / / /    / / /  \/____ // / /   / / // /\____\/   / / /_____/   
 / / /   / / /___/ / /__  / / /_____/ / // / /   / / // / /______  / / /\ \ \     
/ / /   / / //\__\/_/___\/ / /______\/ // / /   / / // / /_______\/ / /  \ \ \    
\/_/    \/_/ \/_________/\/___________/ \/_/    \/_/ \/__________/\/_/    \_\/    
         _             _            _             _            _                  
        _\ \          /\ \         / /\      _   /\ \         /\ \                
       /\__ \        /  \ \       / / /    / /\ /  \ \       /  \ \               
      / /_ \_\      / /\ \ \     / / /    / / // /\ \ \     / /\ \ \              
     / / /\/_/     / / /\ \ \   / / /_   / / // / /\ \_\   / / /\ \_\             
    / / /         / / /  \ \_\ / /_//_/\/ / // /_/_ \/_/  / / /_/ / /             
   / / /         / / /   / / // _______/\/ // /____/\    / / /__\/ /              
  / / / ____    / / /   / / // /  \____\  // /\____\/   / / /_____/               
 / /_/_/ ___/\ / / /___/ / //_/ /\ \ /\ \// / /______  / / /\ \ \                 
/_______/\__\// / /____\/ / \_\//_/ /_/ // / /_______\/ / /  \ \ \                
\_______\/    \/_________/      \_\/\_\/ \/__________/\/_/    \_\/                
                                                                                  
'''
logo_2 = ''' _    __    
| |  / /____
| | / / ___/
| |/ (__  ) 
|___/____/  
'''

def ans_check(guess, a_followers, b_followers):
    if a_followers > b_followers:
        return guess == 'a'
    else:
        return guess == 'b'


def higher_lower_game(data):
    print(logo)
    score = 0
    game_continue = True
    account_a = random.choice(data)
    account_b = random.choice(data)
    while account_a == account_b:
        account_b = random.choice(data)
    

    while game_continue:
        print("Compare A:", formate_data(account_a))
        print(logo_2)
        print("Against B:", formate_data(account_b))

        guess = input("Who has more followers? Type 'A', Type 'B': ").lower()
        while guess != 'a' and guess != 'b':
            guess = input("Invalid option, Please Type 'A', or Type 'B': ").lower()

        is_correct = ans_check(guess, account_a["follower_count"],account_b["follower_count"])

        #score 
        if is_correct:
            score += 1
            print(f"You are right, Your current score is: {score}")
            account_a = account_b
            account_b = random.choice(data)
            while account_a == account_b:
                account_b = random.choice(data)
        else:
            print(f"Sorry, that's wrong. Final score {score}")
            game_continue = False

def formate_data(account):
    name = account["name"]
    description = account["description"]
    country = account["country"]

    return f"{name}, {description}, {country}"

data = [
    {"name": "Cristiano Ronaldo", "follower_count": 600, "description": "a footballer", "country": "Portugal"},
    {"name": "Lionel Messi", "follower_count": 500, "description": "a footballer", "country": "Argentina"},
    {"name": "Selena Gomez", "follower_count": 420, "description": "a musician and actress", "country": "USA"},
    {"name": "Kylie Jenner", "follower_count": 395, "description": "a businesswoman", "country": "USA"},
    {"name": "Dwayne Johnson", "follower_count": 390, "description": "an actor", "country": "USA"},
    {"name": "Ariana Grande", "follower_count": 375, "description": "a musician", "country": "USA"},
    {"name": "Virat Kohli", "follower_count": 270, "description": "a cricketer", "country": "India"},
    {"name": "Taylor Swift", "follower_count": 280, "description": "a musician", "country": "USA"},
    {"name": "Neymar", "follower_count": 220, "description": "a footballer", "country": "Brazil"},
    {"name": "Priyanka Chopra", "follower_count": 92, "description": "an actress", "country": "India"},
]
higher_lower_game(data)