class Player:
    def __init__(self, name):
        self.name = name
        self.cards = []
        self.next = None
        self.prev = None
        self.isTurn = False

    def sort_the_cards(self):
        n = len(self.cards)
        for i in range(n-1):
            for j in range(n-i-1):
                if self.cards[j].priority > self.cards[j+1].priority:
                    self.cards[j], self.cards[j+1] = self.cards[j+1], self.cards[j]


    def draw_cards(self, deck):
        if len(deck)<=0:
            return -1
        
        while len(self.cards)<6:
            if len(deck)>0:
                self.cards.append(deck.pop())

        self.sort_the_cards()

    # defender pes ettiğinde kalan attacker'lar masaya saldırı kartı ekleyebilir 
    def attacker_append_card(self, player, game_round, game, table):         
        
        print_cards_test("PlayGround Cards: \n", table.cards)
        for p in game_round.active_attackers:
            print("Active Attackers: ", p.name)
        print(f"\n\nYou can Attack too {self.name}")
        print_cards_test("Your Cards: ", self.cards)


        try:
            card_to_play_index = int(input(f"Pick a Card {[i for i in range(0,len(self.cards))]}\nif you wanna stop attacking press -1: "))
        except (ValueError, IndexError):
            print("*** Invalid input (not a number) ***")



        # kart eklemek istemezse active attackerlar dan çıkartılır ve
        # sıra bir sonraki öncelikli active attacker a geçer
        if card_to_play_index == -1:
            game_round.active_attackers.remove(player)
            if len(game_round.active_attackers) > 0:
                game_round.current_player = game_round.active_attackers[0]
                game_round.current_player_state = "attacker"
                game_round.isTurn = True
                return
        # başarılı kart eklerse defender give up içinde birdaha aynı attacker için çağırılır
        # o yüzden attacker ları burada güncellemiyoruz
        elif game.isValidAttack(self.cards[card_to_play_index]):
            table.add_card_to_table(self.cards[card_to_play_index])
            self.remove_card(self.cards[card_to_play_index])
            game_round.current_player = game_round.active_attackers[0]
            game_round.current_player_state = "attacker"
            game_round.isTurn = True

        # valid değilse birdaha aynı attacker için döner

        elif game.isValidAttack(self.cards[card_to_play_index]) == False:
            print("\n\n*** Invalid Attack Try Again ***")



    def remove_card(self, card):
        self.cards.remove(card)


    # defender pes ederse çağırılan fonksiyon

    def defender_give_up(self, table, game_round, game, deck):
        game_round.isDefenderGiveUp = True

        # active attacker'lar bitene kadar onlara masaya kart ekleme şansı verilir
        while len(game_round.active_attackers) > 0 and table.count_cards() < 12:
            game_round.active_attackers[0].attacker_append_card(game_round.active_attackers[0] ,game_round, game, table)


        # attacker'lar bitince masadaki kartları defender alır ve round biter
        if len(game_round.active_attackers) >= 0:
            for card in table.cards:
                game_round.defender.cards.append(card)

            print_cards_test("Appended Deck: ", game_round.defender.cards)
            self.isTurn = False
            game_round.current_player = game_round.defender.next
            game_round.current_player_state = "attacker"
            game_round.defender = game_round.current_player.next

            game.isGameOver = game.RoundOver(deck)


    # ***** Attack *****

    def attack(self, table, players, game_round, game):
        self.isTurn = True
        print(f"\n\nYour the Attacker {self.name}")
        print_cards_test("Your Cards: ", self.cards)

        while True:
            try:
                card_to_play_index = int(input(f"Pick a Card {[i for i in range(0,len(self.cards))]}\nif you wanna stop attacking press -1: "))
            
                if card_to_play_index != -1 and (card_to_play_index < 0 or card_to_play_index >= len(self.cards)):
                    print("*** Invalid Num *** \n*** Try Again ***")
                    continue
                break

            except (ValueError):
                print("*** Invalid input (not a number) ***")

        # attacker vaz geçerse oyuncu active attacker lardan çıkartılır 
        
        if card_to_play_index == -1:
            self.isTurn = False
            game_round.active_attackers.remove(self)

            # active attackerlar bitmediyse sıra en öncelikli olana geçer
            if len(game_round.active_attackers) > 0:
                game_round.active_attackers[0].isTurn = True
                game_round.current_player = game_round.active_attackers[0]
                game_round.current_player_state = "attacker"

            # active attackerlar bittiyse ve defender pes etmediyse round biter
            # sıradaki roundda defender attacker olur
            elif len(game_round.active_attackers) == 0:
                if game_round.isDefenderGiveUp == False:
                    game_round.defender.isTurn = True
                    game_round.current_player = game_round.defender
                    game_round.current_player_state = "attacker"
                    game.isGameOver = game.RoundOver(game.card_list)
                    return
                
                # defeneder pes ettiyse fonksiyonu çağırır
                else: 
                    self.defender_give_up(table, game_round, game)


        # attacker'ın hamlesi geçerliyse gerekli güncellemeleri yapar     
        elif game.isValidAttack(self.cards[card_to_play_index]):
            attack_card = self.cards[card_to_play_index]
            self.remove_card(attack_card)
            table.add_card_to_table(attack_card)

            self.isTurn = False
            game_round.defender.isTurn = True
            game_round.current_player = game_round.defender
            game_round.current_player_state = "defender"

        # geçerli değilse uyarır ve bir daha şans verir
        elif game.isValidAttack(self.cards[card_to_play_index]) == False:
            print("\n\n *** Invalid Move Try Again *** ")




    # ***** Defend *****

    def defend(self, table, players, game_round, game, deck):
        print(f"\n\nYour the Defender {game_round.current_player.name}")
        print_cards_test("Your Cards: ", game_round.current_player.cards)

        while True:
            try:
                card_to_play_index = int(input(f"Pick a Card {[i for i in range(0,len(self.cards))]}\nif you wanna stop attacking press -1: "))
            
                if card_to_play_index != -1 and (card_to_play_index < 0 or card_to_play_index >= len(self.cards)):
                    print("*** Invalid Num *** \n*** Try Again ***")
                    continue
                break

            except (ValueError):
                print("*** Invalid input (not a number) ***")

        # defender pes ettiyse rolleri günceller ve defender give up fonk çağırır
        if card_to_play_index == -1:
            self.isTurn = False
            game_round.current_player = game_round.active_attackers[0]
            game_round.current_player.isTurn = True
            game_round.current_player_state = "attacker" 
            game_round.isDefenderGiveUp = True

            self.defender_give_up(table, game_round, game, deck)

                        
        # defend geçerliyse
        elif game.isValidDefense(self.cards[card_to_play_index]):
            table.add_card_to_table(self.cards[card_to_play_index])
            self.remove_card(self.cards[card_to_play_index])

            if table.count_cards() == 12:
                print("defender won the round")
                game_round.isDefenderGiveUp = False
                game.set_new_round_roles()
                game.isGameOver = game.RoundOver(deck)
                return
            
            self.isTurn = False
            game_round.current_player = game_round.active_attackers[0]
            game_round.current_player.isTurn = True
            game_round.current_player_state = "attacker"

        elif game.isValidDefense(self.cards[card_to_play_index]) == False:
            print(" *** Invalid Move Try Again *** ")



def print_cards_test(str, liste):
    print(f"{str}\n")
    a = [b for b in liste]
    object_pri = [obj.priority for obj in a ]
    object_title = [obj.title for obj in a ]
    object_isTrumpsuit = [obj.isTrumpSuit for obj in a ]
    print(f"title: {object_title}\npriority: {object_pri}\nisTrumpSuit: {object_isTrumpsuit}")