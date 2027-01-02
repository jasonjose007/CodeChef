# Chess Ratings
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys
import math

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    T = int(data[0])
    out = []
    
    idx = 1
    for _ in range(T):
        X = int(data[idx])
        Y = int(data[idx+1])
        idx += 2
        
        diff = Y - X
        ans = math.ceil(diff / 8)
        out.append(str(ans))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()