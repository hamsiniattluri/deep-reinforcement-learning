import pygame
import time
import matplotlib.pyplot as plt

from environment import MazeEnvironment
from agent import QLearningAgent

# =========================
# INITIAL SETUP
# =========================
pygame.init()

WIDTH = 400
HEIGHT = 400
CELL_SIZE = 100

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Maze Solver AI")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Environment and Agent
env = MazeEnvironment()
agent = QLearningAgent()

# =========================
# TRAINING SETTINGS (FAST)
# =========================
episodes = 20
max_steps = 50

episode_rewards = []

# =========================
# TRAINING LOOP
# =========================
for episode in range(episodes):

    env.agent_position = [0, 0]
    state = tuple(env.agent_position)

    total_reward = 0

    for step in range(max_steps):   # ✅ FIX: no infinite loop

        action = agent.choose_action(state)
        env.move_agent(action)

        next_state = tuple(env.agent_position)
        reward = env.get_reward()

        total_reward += reward

        agent.update_q_table(state, action, reward, next_state)

        state = next_state

        # stop if goal reached
        if reward == 100:
            break

    episode_rewards.append(total_reward)

print("Training Finished!")

# =========================
# PLOT RESULTS
# =========================
plt.plot(episode_rewards)
plt.title("Episode vs Reward")
plt.xlabel("Episodes")
plt.ylabel("Rewards")
plt.show()

# =========================
# TESTING PHASE (VISUAL)
# =========================
env.agent_position = [0, 0]
running = True

while running:

    pygame.time.delay(50)  # fast animation

    screen.fill(WHITE)

    # Draw maze
    for i in range(4):
        for j in range(4):

            rect = pygame.Rect(
                j * CELL_SIZE,
                i * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )

            if env.maze[i][j] == 'X':
                pygame.draw.rect(screen, BLACK, rect)
            elif env.maze[i][j] == 'G':
                pygame.draw.rect(screen, GREEN, rect)
            else:
                pygame.draw.rect(screen, WHITE, rect)

            pygame.draw.rect(screen, BLUE, rect, 2)

    # Draw agent
    ax, ay = env.agent_position

    pygame.draw.circle(
        screen,
        RED,
        (
            ay * CELL_SIZE + CELL_SIZE // 2,
            ax * CELL_SIZE + CELL_SIZE // 2
        ),
        20
    )

    pygame.display.update()

    # Choose best action (greedy)
    state = tuple(env.agent_position)

    q_values = [agent.get_q_value(state, a) for a in agent.actions]
    best_action = agent.actions[q_values.index(max(q_values))]

    env.move_agent(best_action)

    # Goal reached
    if env.get_reward() == 100:
        print("Goal Reached!")
        time.sleep(2)
        running = False

    # Quit event
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()