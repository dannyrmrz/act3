class DFA:
    def __init__(self):
        self.start = "S0"
        self.accept = {"S1"}
        self.transitions = {
            ("S0", "a"): "S1",
            ("S0", "b"): "S1",
            ("S0", "_"): "S1",

            ("S1", "a"): "S1",
            ("S1", "b"): "S1",
            ("S1", "_"): "S1",
            ("S1", "0"): "S1",
            ("S1", "1"): "S1",
        }

    def run(self, string):
        state = self.start
        print(f"Estado inicial: {state}")

        for char in string:
            state = self.transitions.get((state, char), "dead")
            print(f" --{char}--> {state}")

        return state in self.accept
