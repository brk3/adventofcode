with open('input', 'r') as f:
    p = f.read().strip()

# obbvb

waypoints = ['r','o','y','g','b','v']

count = 0
pos = 0
for c in p:
    #breakpoint()
    #if pos > 0 and c == p[pos-1]:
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
print(count)
