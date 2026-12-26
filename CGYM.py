# Chef and Gym
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    idx = 1
    
    out = []
    for _ in range(t):
        x = int(data[idx])
        y = int(data[idx+1])
        z = int(data[idx+2])
        idx += 3
        
        if z >= x + y:
            out.append("2")
        elif z >= x:
            out.append("1")
        else:
            out.append("0")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()