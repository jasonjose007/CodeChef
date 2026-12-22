# Weights
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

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
        W = int(data[idx])
        X = int(data[idx+1])
        Y = int(data[idx+2])
        Z = int(data[idx+3])
        idx += 4
        
        possible = False
        if W == X or W == Y or W == Z:
            possible = True
        elif W == X + Y or W == X + Z or W == Y + Z:
            possible = True
        elif W == X + Y + Z:
            possible = True
            
        if possible:
            out.append("YES")
        else:
            out.append("NO")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()