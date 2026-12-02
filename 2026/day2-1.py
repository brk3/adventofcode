with open('input', 'r') as f:
    p = f.read().strip()

# obbvb

waypoints = ['r','o','y','g','b','v']

count = 0
pos = 0
for c in p:
    while True:
        pos += 1
        count += 1
        if pos == len(waypoints):
            pos = 0
        if waypoints[pos] == c:
            break
print(count)
