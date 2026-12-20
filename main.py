import random
import os
import time

ranks = [2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K", "A"]
suits = ["Spade", "Club", "Diamond", "Heart"]

class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        return f"{self.suit} | {self.rank}"

    def display_card(self):
        suit_symbol = ' '
        if self.suit == "Spade":
            suit_symbol = "♠"
        elif self.suit == "Club":
            suit_symbol = "♣"
        elif self.suit == "Diamond":
            suit_symbol = "♦"
        else:
            suit_symbol = "♥"
        row = [
            '┌' + 7*'─' + '┐',
            '|' + f"{self.rank:<7}" + '|',
            '|' + '|'.rjust(8, " "),
            '|' + suit_symbol.center(7, " ") + '|',
            '|' + '|'.rjust(8, " "),
            '|' +  f"{self.rank:>7}" + '|',
            '└' + 7*'─' + '┘'
        ]
        return row

class Deck:
    def __init__(self):
        self.cards = list(self.generate())
        self.shuffle()

    def generate(self):
        for suit in suits:
            for rank in ranks:
                yield Card(suit, rank)


    def shuffle(self):
        random.shuffle(self.cards)

    # Return card
    def deal(self):
        if len(self.cards) > 0:
            pick = self.cards[0]
            self.cards.pop(0)
            return pick
        else:
            self.cards = list(self.generate())

class Hand:
    def __init__(self, deck):
        self.cards_display = []
        self.value = 0
        self.cards = list(self.start(deck))

    def start(self, deck):
        # Add 2 cards when starting round
        for i in range(2):
            pick = deck.deal()
            self.update_val(pick)
            self.cards_display.append(self.generate_card_display(pick))
            yield pick

    def hit(self, deck):
        pick = deck.deal()
        self.cards.append(pick)
        self.cards_display.append(self.generate_card_display(pick))
        self.update_val(pick)

    # Generate card appearance
    def generate_card_display(self, card):
        return card.display_card()

    def print_hand(self, n):
        for row in zip(*self.cards_display[0:n]):
            print(" ".join(row))

    def update_val(self, card):
        if card.rank in ["J", "Q", "K"]:
            self.value += 10
        elif card.rank == "A":
            self.value += 1
        else:
            self.value += int(card.rank)



# default_deck = Deck()
# player = Hand(default_deck)
# player.hit(default_deck)

# player.print_hand()

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')




def main():
    running = True
    round = 1
    while running:
        # Prepare the default 2 card for both house and player
        print(f"Start round {round}")
        time.sleep(1.5)
        default_deck = Deck()
        player = Hand(default_deck)
        house = Hand(default_deck)

        turn = True
        isBusted = False
        while turn:
            clear_screen()
            if player.value > 21:
                turn = False
                isBusted = True
                break

            house.print_hand(1)
            print('\n')
            player.print_hand(len(player.cards))
            action = input("Action (Hit/Stand): ")
            if action.lower() == "hit":
                player.hit(default_deck)
            elif action.lower() == "stand":
                turn = False
                clear_screen()
                break
                
        
        if isBusted:
            print("Busted! You Lost")
        else:
            house.hit(default_deck)
            if house.value > 21 or player.value > house.value:
                print("You win!")
            elif player.value == house.value:
                print("Draw!")
            else:
                print("You lost!")
        
        house.print_hand(len(house.cards))
        print('\n')
        player.print_hand(len(player.cards))
        next = input("Continue the round?(y/n) ")
        if next.lower() == 'y':
            round += 1
            print(f"Continue round {round}")
            time.sleep(2)
            clear_screen()
        elif next.lower() == 'n':
            print("Thanks for playing!")
            break
        
            

if __name__ == "__main__":
    main()