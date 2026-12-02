from collections import Counter

def distance(p):
    count = 0
    pos = 0
    for c in p:
        if c == waypoints[pos]:
            pos += 1
            count += 1
            if pos == len(waypoints):
                pos = 0
        while waypoints[pos] != c:
            pos += 1
            count += 1
            if pos == len(waypoints):
                pos = 0
    return count

with open('input', 'r') as f:
    p = f.read().strip()

# rybryb = rrbbyy

waypoints = ['r','o','y','g','b','v']

p_sorted = ''
counts = Counter(p)
for i in range(0, -len(waypoints), -1):
    if waypoints[i] in counts:
        p_sorted += waypoints[i] * counts[waypoints[i]]

print(distance(p_sorted))

# count frequencies
# furthest is itself or next available preceeding
# take all
# run through part 1 algo
