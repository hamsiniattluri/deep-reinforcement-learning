class MazeEnvironment:

    def __init__(self):

        self.maze = [
            ['S', '.', '.', 'X'],
            ['.', 'X', '.', '.'],
            ['.', '.', '.', 'X'],
            ['X', '.', '.', 'G']
        ]

        self.agent_position = [0, 0]

    def display_maze(self):

        for i in range(len(self.maze)):

            row = ""

            for j in range(len(self.maze[i])):

                if [i, j] == self.agent_position:
                    row += "A "

                else:
                    row += self.maze[i][j] + " "

            print(row)

    def move_agent(self, direction):

        x, y = self.agent_position

        if direction == "up":
            new_x, new_y = x - 1, y

        elif direction == "down":
            new_x, new_y = x + 1, y

        elif direction == "left":
            new_x, new_y = x, y - 1

        elif direction == "right":
            new_x, new_y = x, y + 1

        else:
            return

        if 0 <= new_x < 4 and 0 <= new_y < 4:

            if self.maze[new_x][new_y] != 'X':
                self.agent_position = [new_x, new_y]

    def get_reward(self):

        x, y = self.agent_position

        if self.maze[x][y] == 'G':
            return 100

        return -1