# RCB and Playoffs
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts, Mathematics

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    T = int(data[0])
    idx = 1
    
    out = []
    for _ in range(T):
        X = int(data[idx])
        Y = int(data[idx+1])
        Z = int(data[idx+2])
        idx += 3
        
        max_possible_points = X + Z * 2
        if max_possible_points >= Y:
            out.append("YES")
        else:
            out.append("NO")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()