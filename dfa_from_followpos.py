class DFAFromFollowpos:
    def __init__(self, start_state, followpos, symbols, end_position):
        self.start_state = frozenset(start_state)
        self.followpos = followpos
        self.symbols = symbols
        self.end_position = end_position

        self.states = []
        self.transitions = {}
        self.accepting_states = []

    def build(self, pos_to_symbol):
        unmarked = [self.start_state]
        self.states.append(self.start_state)

        while unmarked:
            state = unmarked.pop(0)

            # Estado de aceptación si contiene #
            if self.end_position in state:
                self.accepting_states.append(state)

            for symbol in self.symbols:
                next_state = set()

                for pos in state:
                    if pos_to_symbol.get(pos) == symbol:
                        next_state |= self.followpos.get(pos, set())

                if next_state:
                    next_state = frozenset(next_state)
                    self.transitions[(state, symbol)] = next_state

                    if next_state not in self.states:
                        self.states.append(next_state)
                        unmarked.append(next_state)

        return self.states, self.transitions, self.accepting_states
