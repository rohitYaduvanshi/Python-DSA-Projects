import random

def deal_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    return random.choice(cards)

def calculate_score(cards):
    # rule: blackjack check
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    # rule: ace ko 1 banana
    if sum(cards) > 21 and 11 in cards:
        cards.remove(11)
        cards.append(1)
    # rule: sum return karo
    return sum(cards)

def compare(user_score, dealer_score):
    if user_score == dealer_score:
        return "Draw"
    elif dealer_score == 0:
        return "Dealer has BlackJack, you lose"
    elif user_score == 0:
        return "You have BlackJack, you win"
    elif user_score > 21:
        return "You went over, you lose"
    elif dealer_score > 21:
        return "Dealer went over, you win"
    elif user_score > dealer_score:
        return "You win"
    else:
        return "You lose"

from BlackJack_art import logo

def play_game():
    print(logo)
    user_cards = []
    dealer_cards = []
    for _ in range(2):
        # User_cards me card append karo 
        user_cards.append(deal_card())
        # Dealer_cards mein card append karo
        dealer_cards.append(deal_card())
    
    is_game_over = False

    while not is_game_over:
        user_score = calculate_score(user_cards)
        dealer_score = calculate_score(dealer_cards)
        print(f"Your cards: {user_cards}, current score: {user_score}")
        print(f"Dealer's first card: {dealer_cards[0]}")

        if user_score == 0 or dealer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            user_should_deal = input("Type 'y' to get another card, type 'n' to pass: ")
            if user_should_deal == 'y':
                user_cards.append(deal_card())
                user_score = calculate_score(user_cards)
                print(f"Your cards: {user_cards}, current score: {user_score}")
                if user_score > 21:
                    is_game_over = True
            else:
                is_game_over = True

    while dealer_score != 0 and dealer_score < 17:
        dealer_cards.append(deal_card())
        dealer_score = calculate_score(dealer_cards)

    print(f"\nYour final hand: {user_cards}, final score: {user_score}")
    print(f"Dealer's final hand: {dealer_cards}, final score: {dealer_score}")
    print(compare(user_score, dealer_score))

if __name__ == "__main__":
    while input("Do you want to play a game of Blackjack? Type 'y' or 'n' : ") == 'y':
        print('\n' * 20)
        play_game()