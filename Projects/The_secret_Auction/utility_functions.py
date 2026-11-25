import os

# This function clears terminal.
def clear_screen():
    os.system('cls')


# This function tries to convert "bid_amount" from strings to float. if typecasting is successful,
    # It returns True, else False
def is_bid_value_valid(bid_amount):
    try:
        float(bid_amount)
        return True
    except ValueError:
        print("\nKindly enter a valid number.\n")
        return False

# This function checks the validity of the user response to the questions "Are there other bidders
# Excepted values are "yes", "no","y","n".

def is_input_valid(are_there_any_bidders):
    if are_there_any_bidders not in ["yes", "no"]:
        return False
    return True   #this means that input to any_other_bidder is valid

def print_winner(bidder_dictionary):
    # This function takes bids_dictonary as input and print the winner name with the bid amount
    winner = ""
    highest_bid = float("-inf") # Assuming highest bid to be negative infinity
    for bidder in bidder_dictionary:
        bid_value = bidder_dictionary[bidder]
        if bid_value > highest_bid:
            highest_bid = bid_value
            winner = highest_bid
    print(f"\nThe winner of the auction is {winner} with the bid value of ${highest_bid}")




