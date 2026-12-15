# Is the Score Consistent
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts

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
        A = int(data[idx])
        B = int(data[idx+1])
        C = int(data[idx+2])
        D = int(data[idx+3])
        idx += 4
        
        if C >= A and D >= B:
            out.append("POSSIBLE")
        else:
            out.append("IMPOSSIBLE")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()