import random

ranks = [2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K", "A"]
suits = ["Spade", "Club", "Diamond", "Heart"]

class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        return f"{self.suit} | {self.rank}"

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

    def deal(self):
        if len(self.cards) > 0:
            pick = self.cards[0]
            self.cards.pop(0)
            return pick
        else:
            self.cards = list(self.generate())

class Hand:
    def __init__(self, deck):
        self.cards = list(self.start(deck))

    def start(self, deck):
        # Add 2 cards when starting round
        for i in range(2):
            yield deck.deal()

    def hit(self, deck):
        self.cards.append(deck.deal())


default_deck = Deck()
player = Hand(default_deck)
player.hit(default_deck)
for card in player.cards:
    print(card)

