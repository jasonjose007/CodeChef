# Monopoly in Chefland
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
        r1 = int(data[idx])
        r2 = int(data[idx+1])
        r3 = int(data[idx+2])
        idx += 3
        
        if r1 > (r2 + r3) or r2 > (r1 + r3) or r3 > (r1 + r2):
            out.append("Yes")
        else:
            out.append("No")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()