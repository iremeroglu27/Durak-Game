
class Game:
    def __init__(self, players, game_round, card_list, table):
        self.players = players
        self.game_round = game_round
        self.card_list = card_list
        self.table = table
        self.isGameOver = False

    # defend geçerli mi kontrol eder
    def isValidDefense(self, card_to_play):
        if self.table.cards[-1].isTrumpSuit == False:
            if card_to_play.suit == self.table.cards[-1].suit and card_to_play.priority > self.table.cards[-1].priority:
                return True
            if card_to_play.isTrumpSuit == True:
                return True
            
        elif self.table.cards[-1].isTrumpSuit == True:
            if card_to_play.isTrumpSuit == True and card_to_play.priority > self.table.cards[-1].priority:
                return True       
        else:
            return False

    # attack geçerli mi kontrol eder
    def isValidAttack(self, card_to_play):
        if len(self.table.cards)==0:
            return True
        elif len(self.table.cards)>0:
            value_list = [card.value for card in self.table.cards ]
            if card_to_play.value in value_list:
                return True
        else:
            return False
        
    # round bittikten sonra rolleri günceller
    def set_new_round_roles(self):
        if self.game_round.isDefenderGiveUp:
            self.game_round.current_player = self.game_round.defender.next

        elif self.game_round.isDefenderGiveUp == False:
            self.game_round.current_player = self.game_round.defender
        
        self.game_round.current_player_state = "attacker"
        self.game_round.defender = self.game_round.current_player.next
        
    
    # round bittikten sonra yeni önceliğe göre activ attackers listesini hesaplar
    def calculate_new_attackers(self):
        new_attackers = []
        if self.game_round.isDefenderGiveUp == True:
            p1 = self.game_round.defender.prev
            new_attackers.append(p1)
            # *******************************
            p = self.game_round.defender.next
            while p != self.game_round.defender.prev:
                new_attackers.append(p)
                p = p.next
            self.game_round.active_attackers = new_attackers
            return
            
        elif self.game_round.isDefenderGiveUp == False:
            new_defender = self.game_round.defender.next
            p = self.game_round.defender
            new_attackers.append(p)

            player = new_defender.next
            while player != p:
                new_attackers.append(player)
                player = player.next

        self.game_round.active_attackers = new_attackers


    # kartları biten oyuncuların listesini döndürür
    def check_players_to_delete(self):
        delete_players = []
        for player in self.players:
            if len(player.cards) == 0:
                delete_players.append(player)
        return delete_players


    # kazana oyuncuları players listesinden silip double linked list yapısını günceller
    def CleanWonPlayers(self):
        delete_players = self.check_players_to_delete()

        for player in delete_players:
            if len(self.players)>2:
                player.prev.next = player.next
                player.next.prev = player.prev

                if player in self.game_round.active_attackers:
                    self.game_round.active_attackers.remove(player)

                if player in self.players:
                    self.players.remove(player)

            if len(self.players)==2:
                
                if player in self.game_round.active_attackers:
                    self.game_round.active_attackers.remove(player)

                if player in self.players:
                    self.players.remove(player)

            if self.game_round.defender not in self.players:
                alive_player = self.game_round.defender.next
                while alive_player not in self.players:
                    alive_player = alive_player.next

                second_alive_player = alive_player.next
                while second_alive_player not in self.players and second_alive_player != alive_player:
                    second_alive_player = second_alive_player.next
                
                self.game_round.current_player = alive_player
                self.game_round.current_player_state = "attacker"

                self.game_round.defender = alive_player.next

                if second_alive_player != alive_player.next:
                    self.game_round.defender = second_alive_player

                
            
            
    # oyun bitti mi kim kaybetti ya da berabere kalınıp kalınmadığını yazdırır          
    def check_is_game_over(self):
        if len(self.players)==1:
            print(f"\n\n*** Game is Over. ***\n\n*** {self.players[0].name} is Lost. ***")
            return True
        elif len(self.players)==0:
            print(f"\n\n*** Game is Over. ***\n\n*** Draw ***")
            return True
        return False
    
    # round bitince doğru sırayla fonksiyonları çağırır
    def RoundOver(self, deck):
        self.table.clear_table()
        for player in self.players:
            player.draw_cards(deck)
        
        # self.set_new_round_roles()
        self.calculate_new_attackers()
        self.CleanWonPlayers()
        if not self.check_is_game_over():
            self.calculate_new_attackers()
            
        
        self.game_round.isDefenderGiveUp = False
        return self.check_is_game_over()