import random
from card import Card
from deck import Deck
from my_round import Round
from table import Table
from player import Player
from game import Game



def prepare_for_game():
    deck = Deck()

    p1 = Player("player1")
    p2 = Player("player2")
    p3 = Player("player3")
    p4 = Player("player4")
    p1.next = p2
    p2.next = p3
    p3.next = p4
    p4.next = p1

    p4.prev = p3
    p3.prev = p2
    p2.prev = p1
    p1.prev = p4

    players = [p1,p2,p3,p4]

    card_list = []
    # Build deck
    for suit,symbol in deck.suits_symbols.items():
        for value, pri in deck.title_priority.items():
            card_list.append(Card(suit,value,f"{value}{symbol}", False, pri))
    random.shuffle(card_list)

    # Find the TrumpSuit/ Top Card
    top_card = Card()
    top_card = card_list.pop()
    for card in card_list:
        if card.suit == top_card.suit:
            card.isTrumpSuit = True
            card.priority += 9

    # giving the cards
    for player in players:
        if len(card_list)!=0:
            while len(player.cards) < 6:
                player.cards.append(card_list.pop())

    # sort the cards
    for player in players:
        player.sort_the_cards()

    # print_cards_test(player1.cards)
    # print_cards_test(player2.cards)

    game_round = Round(p2, [p1, p3, p4], p1, "attacker")

    return players,card_list, game_round

def print_cards_test(str, liste):
    print(f"{str}\n")
    a = [b for b in liste]
    object_pri = [obj.priority for obj in a ]
    object_title = [obj.title for obj in a ]
    object_isTrumpsuit = [obj.isTrumpSuit for obj in a ]
    print(f"title: {object_title}\npriority: {object_pri}\nisTrumpSuit: {object_isTrumpsuit}")




def game():
    players, card_list, game_round  = prepare_for_game()

    table = Table()
    my_game = Game(players, game_round, card_list, table)
    my_game.isGameOver = False
    

    while my_game.isGameOver==False:
        print_cards_test("\nPlayground Cards: ", table.cards)
        for player in game_round.active_attackers:
            print("Active Attackers: ", player.name)
        
        if game_round.current_player_state == "attacker":
            game_round.current_player.attack(table, players, game_round, my_game)

        elif game_round.current_player_state == "defender":
            game_round.current_player.defend(table, players, game_round, my_game, card_list)

    
game()