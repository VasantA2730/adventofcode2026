import sys

mapping = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}

def get_distance(inp):
    res = 0
    prev = 'r'

    for curr in inp:
        amt = mapping[curr] - mapping[prev]

        if amt <= 0:
            res += 6 - mapping[prev] + mapping[curr]
        else:
            res += amt
        
        prev = curr

    return res

def rearrange(inp):
    counts = [0 for _ in range(6)]

    for c in inp:
        counts[mapping[c]] += 1
    
    l, r = 0, 5
    chars = "roygbv"
    res = ""

    for i in [0, 5, 4, 3, 2, 1]:
        res += chars[i] * counts[i] 

    return res

def main():
    if len(sys.argv) != 3:
        print('Usage: sol.py <-g|-r> <input_file>. -g to get distance, -r to rearrange into optimal order')    
    
    with open(sys.argv[2]) as f:
        inp = f.readline().strip()

    if sys.argv[1] == '-g':
        print(get_distance(inp))
    elif sys.argv[1] == '-r':
        print(rearrange(inp))
        print(get_distance(rearrange(inp)))
    else:
        print('Usage: sol.py <-g|-r> <input_file>. -g to get distance, -r to rearrange into optimal order')  

if __name__ == '__main__':
    main()