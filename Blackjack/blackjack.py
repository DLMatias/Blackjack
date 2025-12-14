import random
import sys
import os
import time
from collections import (namedtuple)
RED = "\033[31m"
WHITE = "\033[97m"
RESET = "\033[0m"

Card = namedtuple('Card', ['rank', 'suit', 'value'])
###Spades
ace_spades = Card('A','♠',11)
two_spades = Card('2','♠',2)
three_spades = Card('3','♠',3)
four_spades = Card('4','♠',4)
five_spades = Card('5','♠',5)
six_spades = Card('6','♠',6)
seven_spades = Card('7','♠',7)
eight_spades = Card('8','♠',8)
nine_spades = Card('9','♠',9)
ten_spades = Card('10','♠',10)
jack_spades = Card('J','♠',10)
queen_spades = Card('Q','♠',10)
king_spades = Card('K','♠',10)
###Hearts
ace_hearts = Card('A','♥',11)
two_hearts = Card('2','♥',2)
three_hearts = Card('3','♥',3)
four_hearts = Card('4','♥',4)
five_hearts = Card('5','♥',5)
six_hearts = Card('6','♥',6)
seven_hearts = Card('7','♥',7)
eight_hearts = Card('8','♥',8)
nine_hearts = Card('9','♥',9)
ten_hearts = Card('10','♥',10)
jack_hearts = Card('J','♥',10)
queen_hearts = Card('Q','♥',10)
king_hearts = Card('K','♥',10)
###Diamonds
ace_diamonds = Card('A','♦',11)
two_diamonds = Card('2','♦',2)
three_diamonds = Card('3','♦',3)
four_diamonds = Card('4','♦',4)
five_diamonds = Card('5','♦',5)
six_diamonds = Card('6','♦',6)
seven_diamonds = Card('7','♦',7)
eight_diamonds = Card('8','♦',8)
nine_diamonds = Card('9','♦',9)
ten_diamonds = Card('10','♦',10)
jack_diamonds = Card('J','♦',10)
queen_diamonds = Card('Q','♦',10)
king_diamonds = Card('K','♦',10)
###Clubs
ace_clubs = Card('A','♣',11)
two_clubs = Card('2','♣',2)
three_clubs = Card('3','♣',3)
four_clubs = Card('4','♣',4)
five_clubs = Card('5','♣',5)
six_clubs = Card('6','♣',6)
seven_clubs = Card('7','♣',7)
eight_clubs = Card('8','♣',8)
nine_clubs = Card('9','♣',9)
ten_clubs = Card('10','♣',10)
jack_clubs = Card('J','♣',10)
queen_clubs = Card('Q','♣',10)
king_clubs = Card('K','♣',10)

deck = [ ace_spades,two_spades, three_spades, four_spades, five_spades, six_spades, seven_spades, eight_spades, nine_spades, ten_spades, jack_spades, queen_spades, king_spades,
         ace_hearts,  two_hearts, three_hearts, four_hearts, five_hearts, six_hearts, seven_hearts, eight_hearts, nine_hearts, ten_hearts, jack_hearts, queen_hearts, king_hearts,
         ace_diamonds, two_diamonds, three_diamonds, four_diamonds, five_diamonds, six_diamonds, seven_diamonds, eight_diamonds, nine_diamonds, ten_diamonds, jack_diamonds, queen_diamonds, king_diamonds,
         ace_clubs,  two_clubs, three_clubs, four_clubs, five_clubs, six_clubs, seven_clubs, eight_clubs, nine_clubs, ten_clubs, jack_clubs, queen_clubs, king_clubs
]

player_hand = []

dealer_hand = []

def game_start():
    while True:
        start = input("Welcome to the Blackjack table. Type 'deal me in' to start.\n> ")
        if start.lower().strip() == "deal me in":
            print_divider()  # optional visual separator before the game begins
            break  # exits the loop and continues to the game
        else:
            print("Invalid input. Please type 'deal me in' to begin.")

def clear_screen():
    """Clear the terminal screen (cross-platform)."""
    # Works on Windows ('cls') and macOS/Linux ('clear')
    os.system('cls' if os.name == 'nt' else 'clear')

def print_divider():
    """Print a horizontal dashed line for clarity."""
    print("\n" + "-" * 50 + "\n")

def render_card(card):
    """Return a string representation of a single card in ASCII art with colored suits."""
    rank = card.rank
    suit = card.suit

    # Choose color based on suit
    color = RED if suit in ["♥", "♦"] else WHITE

    # Ensure ranks fit evenly
    rank_display = rank if len(rank) == 2 else rank + " "

    # Build ASCII card lines
    card_art = [
        "┌─────────┐",
        f"│{rank_display}       │",
        "│         │",
        f"│   {color}{suit}{RESET}     │",   # colored suit in center
        "│         │",
        f"│       {rank_display}│",
        "└─────────┘"
    ]
    return "\n".join(card_art)

def render_hand(hand, hide_first_card=False):
    """Prints all cards in a hand horizontally. Optionally hides the first card."""
    cards_to_render = []

    for i, card in enumerate(hand):
        if hide_first_card and i == 0:
            cards_to_render.append([
                "┌─────────┐",
                "│░░░░░░░░░│",
                "│░░░░░░░░░│",
                "│░░░░░░░░░│",
                "│░░░░░░░░░│",
                "│░░░░░░░░░│",
                "└─────────┘"
            ])
        else:
            cards_to_render.append(render_card(card).split("\n"))

    # Combine the cards horizontally, line by line
    for row in zip(*cards_to_render):
        print(" ".join(row))

def deal_to_player():
    player_hand.append(deck.pop())

def deal_to_dealer():
    dealer_hand.append(deck.pop())

def initial_deal():
    player_hand.append(deck.pop())
    dealer_hand.append(deck.pop())
    player_hand.append(deck.pop())
    dealer_hand.append(deck.pop())

def describe_game_state(show_all_dealer_cards=False):
    print("\nDealer's hand:")
    if show_all_dealer_cards:
        render_hand(dealer_hand)
    else:
        render_hand(dealer_hand, hide_first_card=True)

    print("\nYour hand:")
    render_hand(player_hand)
    print()

def describe_hidden_dealer_hand():
    """Show only the dealer's second card; hide the first."""
    if len(dealer_hand) >= 2:
        hidden_card = "?"
        visible_card = f"{dealer_hand[1].rank}{dealer_hand[1].suit}"
        print(f"Dealer's hand: {hidden_card}, {visible_card}")
    else:
        # Fallback if the dealer somehow has less than 2 cards
        dealer_hand_description = ", ".join(f"{Card.rank}{Card.suit}" for Card in dealer_hand)
        print(f"Dealer's hand: {dealer_hand_description}")

def calculate_total(hand):
    total = 0
    aces = 0
    for Card in hand:
        if Card.rank == 'A':
            aces += 1
        total += Card.value
    while total > 21 and aces > 0:
        total -= 10   # switch one Ace from 11 to 1 (difference of 10)
        aces -= 1
    return total

def check_blackjack(total):
    return total == 21

def check_bust(total):
    return total > 21

def calculate_player_total():
    return calculate_total(player_hand)

def calculate_dealer_total():
    return calculate_total(dealer_hand)

def declare_winner():
    if calculate_total(player_hand) > calculate_total(dealer_hand):
        print("You win!")
    elif calculate_total(player_hand) < calculate_total(dealer_hand):
        print("Dealer wins.")
    elif calculate_total(player_hand) == calculate_total(dealer_hand):
        print("Push. Hand totals are equal. Its a tie. Weird.")


def player_turn():
    while True:
        choice = input("Hit or stand?\n> ")

        if choice.lower() == "hit":
            deal_to_player()
            player_total = calculate_player_total()
            describe_game_state()
            print_divider()

            if check_blackjack(player_total):
                print("Blackjack! You win!")
                return "blackjack"

            elif check_bust(player_total):
                print("Bust! Dealer wins!")
                return "bust"

            else:
                print(f"Your total is now {player_total}.")

        elif choice.lower() == "stand":
            print("You stand.")
            return "stand"

        else:
            print("Invalid input. Please type 'hit' or 'stand'.")

def initial_blackjack_check():
    """Check for immediate blackjack for both player and dealer after the initial deal."""
    player_total = calculate_player_total()
    dealer_total = calculate_dealer_total()

    # Both have blackjack — automatic push
    if check_blackjack(player_total) and check_blackjack(dealer_total):
        print("Both you and the dealer have Blackjack! Push!")
        return True  # round ends immediately

    # Player only
    elif check_blackjack(player_total):
        print("Blackjack! You win immediately!")
        return True  # round ends immediately

    # Dealer only
    elif check_blackjack(dealer_total):
        print("Dealer has Blackjack!")
        describe_game_state(show_all_dealer_cards=True)  # show dealer's full hand
        print("Dealer wins automatically.")
        return True  # round ends immediately

    # No blackjack — game continues
    return False

def has_soft_17(hand):
    total = 0
    aces = 0

    # Calculate total and count Aces
    for card in hand:
        total += card.value
        if card.rank == 'A':
            aces += 1

    # A soft 17 means total == 17 *and* there’s an Ace that could still count as 11
    return total == 17 and aces > 0


def dealer_turn():
    describe_game_state(show_all_dealer_cards=True)
    dealer_total = calculate_dealer_total()

    while dealer_total < 17 or (dealer_total == 17 and has_soft_17(dealer_hand)):
        deal_to_dealer()
        dealer_total = calculate_dealer_total()
        describe_game_state(show_all_dealer_cards=True)
        print(f"Dealer hits. Total is now {dealer_total}.")
        time.sleep(1)

        if check_blackjack(dealer_total):
            print("Blackjack! The dealer wins.")
            return "dealer_blackjack"

        if check_bust(dealer_total):
            print("Dealer busts. You win!")
            return "dealer_bust"

    print(f"Dealer stands at {dealer_total}.")
    return "dealer_stand"

def reset_game():
    global deck, player_hand, dealer_hand

    # Rebuild the full deck from your existing cards
    deck = [
        ace_spades,two_spades,three_spades,four_spades,five_spades,six_spades,seven_spades,eight_spades,nine_spades,ten_spades,jack_spades,queen_spades,king_spades,
        ace_hearts,two_hearts,three_hearts,four_hearts,five_hearts,six_hearts,seven_hearts,eight_hearts,nine_hearts,ten_hearts,jack_hearts,queen_hearts,king_hearts,
        ace_diamonds,two_diamonds,three_diamonds,four_diamonds,five_diamonds,six_diamonds,seven_diamonds,eight_diamonds,nine_diamonds,ten_diamonds,jack_diamonds,queen_diamonds,king_diamonds,
        ace_clubs,two_clubs,three_clubs,four_clubs,five_clubs,six_clubs,seven_clubs,eight_clubs,nine_clubs,ten_clubs,jack_clubs,queen_clubs,king_clubs
    ]

    random.shuffle(deck)  # reshuffle deck each round
    player_hand.clear()
    dealer_hand.clear()



def main():
    game_start()

    while True:
        reset_game()
        clear_screen()
        time.sleep(0.5)

        initial_deal()
        print_divider()
        describe_game_state()
        time.sleep(1)

        if initial_blackjack_check():
            time.sleep(1.5)
        else:
            outcome = player_turn()
            time.sleep(1)

            if outcome == "bust":
                # Player already lost; skip dealer
                time.sleep(1.5)

            elif outcome == "blackjack":
                # Player already won; skip dealer
                time.sleep(1.5)

            else:
                # Only run dealer if player stands
                clear_screen()
                print("Dealer reveals their hand...")
                time.sleep(1)
                dealer_outcome = dealer_turn()
                time.sleep(1)

                if dealer_outcome == "dealer_stand":
                    declare_winner()
                    time.sleep(1.5)
                # Dealer busts or blackjack already handled in dealer_turn()

        # Ask if they want to play again
        while True:
            print_divider()
            again = input("Play again? Type 'one more round' to restart. Type 'exit' to end game:\n> ").strip().lower()

            if again == "one more round":
                clear_screen()
                break  # restart game loop

            elif again == "exit":
                print("Thanks for playing! Goodbye.")
                time.sleep(1.5)
                clear_screen()



if __name__ == "__main__":
    main()


