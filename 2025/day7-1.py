
grid = []

with open('input', 'r') as f:
    for line in f:
        grid.append([col for col in line.strip()])

state = [0] * len(grid[0])
splits = 0

for row in range(len(grid)):
    for col in range(len(grid[0])):
        if grid[row][col] == 'S':
            state[col] = 1

        if grid[row][col] == '^':
            if state[col] == 1:
                state[col] = 0
                splits += 1
            else:
                state[col] = 1

            if col > 0:
                state[col-1] = 1
            if col < len(grid):
                state[col+1] = 1

print(splits)
