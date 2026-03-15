class Table:
    def __init__(self):
        self.cards= []

    def add_card_to_table(self, card):
        self.cards += [card]
    
    def show(self):
        return self.cards
    
    def clear_table(self):
        self.cards = []

    def count_cards(self):
        return len(self.cards)