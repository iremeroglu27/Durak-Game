class Round:
    def __init__(self, defender, active_attackers, current_player, current_player_state):
        self.defender = defender
        self.active_attackers = active_attackers
        self.current_player = current_player
        self.current_player_state = current_player_state
        self.isFirstMove = False
        self.isDefenderGiveUp = False