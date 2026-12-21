# Blackjack CLI

A command-line game of blackjack written in Python, built to practice object-oriented programming.

## Features

- Play against a dealer with standard blackjack rules (hit, stand, dealer hits with basic decision making function)
- Cards drawn as ASCII art in the terminal
- Face-down dealer card until the dealer's turn
- Blackjack, bust, and draw

## Requirements

- Python 3.12.3
- No external libraries (standard library only)

## How to Play

1. You and the dealer each get 2 cards.
2. Type `hit` to hit (take a card) or `stand` to stand.
3. Get as close to 21 as you can without going over.
4. The dealer must hit until reaching 15 or more.

## What I Learned

- Designing classes (`Card`, `Deck`, `Hand`) and making them work together
- Composition: a deck holds cards, a hand holds cards
- Building a terminal UI with string formatting and `zip`

## Possible Improvements

- Betting and chip balance
- Double down and split
- Multiple decks
- Save high scores to a file

## Screenshot

<img width="652" height="504" alt="image" src="https://github.com/user-attachments/assets/abc6d063-3ee5-4879-a246-2413abefea1f" />
<img width="601" height="516" alt="image" src="https://github.com/user-attachments/assets/53c14276-488c-434f-8d0c-52d853887f22" />
