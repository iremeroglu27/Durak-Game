# 🃏 Durak Card Game

A modular, **object-oriented Python implementation** of the classic Eastern European card game, **Durak** (The Fool). This project simulates the complete game logic including attack/defense cycles, trump suit mechanics, and advanced player management.

---

## 🚀 Features

- **Strategic Combat:** Full implementation of `isValidAttack` and `isValidDefense` logic.
- **Trump Suit Mechanics:** Special priority handling for the trump suit (Koz) using a 36-card deck structure.
- **Circular Player Logic:** Managed via a **Circular Doubly Linked List** (`self.next` and `self.prev` pointers) to handle seamless turn rotations.
- **Dynamic Roles:** Automated switching between **Attacker** and **Defender** roles based on game flow.
- **Game States:** Score tracking, deck exhaustion, and automatic "Durak" (loser) detection.

---

## 🧩 Tech Stack

- **Python 3**
- **OOP Principles:** Modular architecture using classes for `Card`, `Deck`, `Player`, `Table`, and `Game`.
- **Data Structures:** **Doubly Linked List** for efficient player rotation and winner removal from the circle.

---

## 🎮 How to Play

- **The Goal:** Be the first to empty your hand. The last player with cards is the Durak.
- **Attack:** Play a card to start a round. You can add more cards if their values match any card currently on the table.
- **Defend:** The defender must play a higher card of the same suit or any Trump card to beat the attack.
- **Linked Turn System:** Uses a bidirectional linked list to determine the next player. If a defense is successful, the defender becomes the next attacker.
- **Draw Cards:** After each round, players draw from the deck to maintain a minimum of 6 cards in hand.
- **The Catch:** If you cannot defend, you must pick up all the cards currently on the table!
