from collections import Counter

with open('input') as f:
    nums = [int(c) for c in f.readlines()]

ans = 1
for i in Counter(nums).most_common()[:-4:-1]:
    ans *= i[0]
print(ans)

