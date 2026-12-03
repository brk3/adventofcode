p = []
with open('input') as f:
    for line in f.readlines():
        p += [[c for c in line.strip()]]

"""
scan rows col by col horizontally till find hash
scan remaining corners of square using offset for matching hashes
"""
count = 0
N = len(p)
for row in range(N):
    for col in range(N):
        # top left
        if p[row][col] == '#':
            for i in range(col+1, N):
                if p[row][i] == '#':
                    d = i - col
                    # top right
                    if (row+d < len(p) and col+d < len(p) and p[row+d][col+d] == '#' and
                        # bottom right
                        p[row+d][col+d] == '#' and
                        # bottom left
                        p[row+d][col] == '#'):
                        count += 1
print(count)
