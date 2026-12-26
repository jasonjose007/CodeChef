# Chef and Water Bottles
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts, Mathematics, Basic Math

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
        N = int(data[idx])
        X = int(data[idx+1])
        K = int(data[idx+2])
        idx += 3
        
        max_possible = K // X
        ans = min(N, max_possible)
        out.append(str(ans))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()