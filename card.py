class Card:
    def __init__(self, suit="", value=0, title="", isTrumpSuit=False, priority=0):
        self.suit = suit
        self.value = value
        self.title = title
        self.isTrumpSuit = isTrumpSuit
        self.priority = priority
        self.isAttackCard = False
        self.isDefendCard = False


    def __str__(self):
        return f"title: {self.title} pri: {self.priority}"