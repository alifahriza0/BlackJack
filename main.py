ranks = [2, 3, 4, 5, 6, 7, 8, 9, 10, "Jack", "Queen", "King", "Ace"]
suits = ["Spade", "Club", "Diamond", "Heart"]

class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank
        if rank in ["Jack", "Queen", "King"]:
            self.value = 10
        elif rank == "Ace":
            self.value = 11
        else:
            self.value = int(rank)

class Deck:
    def __init__(self):
        self.cards = list(self.generate())

    def generate(self):
        for suit in suits:
            for rank in ranks:
                yield Card(suit, rank)

    def add_card(self, *cards):
        for card in cards:
            self.cards.append(card)

    def shuffle(self):
        pass


default_deck = Deck()
for card in default_deck.cards:
    print(f"{card.rank} | {card.suit}")

