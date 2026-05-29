import random

class QLearningAgent:

    def __init__(self):

        self.q_table = {}

        self.actions = ["up", "down", "left", "right"]

        self.learning_rate = 0.1
        self.discount_factor = 0.9
        self.epsilon = 0.2

    def get_q_value(self, state, action):

        return self.q_table.get((state, action), 0)

    def choose_action(self, state):

        if random.uniform(0, 1) < self.epsilon:
            return random.choice(self.actions)

        q_values = [self.get_q_value(state, a) for a in self.actions]

        max_q = max(q_values)

        best_actions = [
            self.actions[i]
            for i in range(len(self.actions))
            if q_values[i] == max_q
        ]

        return random.choice(best_actions)

    def update_q_table(self, state, action, reward, next_state):

        old_q = self.get_q_value(state, action)

        future_q = max(
            [self.get_q_value(next_state, a) for a in self.actions]
        )

        new_q = old_q + self.learning_rate * (
            reward + self.discount_factor * future_q - old_q
        )

        self.q_table[(state, action)] = new_q