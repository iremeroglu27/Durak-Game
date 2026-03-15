class Deck:
    def __init__(self):
        self.card_list = []
        self.suits_symbols = {'diamonds': '♦', 'clubs': '♣',
                     'hearts': '♥', 'spades': '♠'}
        self.title_priority = {"6": 6, "7": 7, "8": 8,
                      "9": 9, "10": 10, "J": 11, "Q": 12, "K": 13, "A": 14}
        self.TrumpSuit = ""

    def __len__(self):
        return len(self.card_list)
                
    def __str__(self):
        return "Deck has {} cards left".format(len(self.card_list))