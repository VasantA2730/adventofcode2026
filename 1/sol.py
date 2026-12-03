import sys

counter = {}

top3 = [None, None, None]

for line in sys.stdin:
    if line in counter:
        counter[line] += 1
    else:
        counter[line] = 1
    
    if top3[0] == None or counter[line] > top3[0][0]:
        top3[2] = top3[1]
        top3[1] = top3[0]
        top3[0] = (counter[line], line)
    elif top3[1] == None or counter[line] > top3[1][0]:
        top3[2] = top3[1]
        top3[1] = (counter[line], line)
    elif top3[2] == None or counter[line] > top3[2][0]:
        top3[2] = (counter[line], line)

top3 = [int(i[0]) for i in sorted(counter.items(), key=lambda k: k[1])[:3]]
print(top3[0] * top3[1] * top3[2])