class HealthDFA:
    
    def __init__(self):

        self.states = {
            "Stable",
            "Warning",
            "Critical",
            "Emergency"
        }

        self.alphabet = {"N", "H", "L", "C"}

        self.start_state = "Stable"

        self.accept_states = {"Emergency"}

        self.transitions = {

            "Stable": {
                "N": "Stable",
                "H": "Warning",
                "L": "Warning",
                "C": "Emergency"
            },

            "Warning": {
                "N": "Stable",
                "H": "Critical",
                "L": "Warning",
                "C": "Emergency"
            },

            "Critical": {
                "N": "Warning",
                "H": "Critical",
                "L": "Critical",
                "C": "Emergency"
            },

            "Emergency": {
                "N": "Emergency",
                "H": "Emergency",
                "L": "Emergency",
                "C": "Emergency"
            }
        }

        self.current_state = self.start_state

    def process_string(self, input_string):

        self.current_state = self.start_state

        history = [self.current_state]

        for symbol in input_string:

            if symbol not in self.alphabet:
                raise ValueError(
                    f"Invalid symbol: {symbol}"
                )

            self.current_state = self.transitions[
                self.current_state
            ][symbol]

            history.append(self.current_state)

        accepted = (
            self.current_state
            in self.accept_states
        )

        return self.current_state, history, accepted