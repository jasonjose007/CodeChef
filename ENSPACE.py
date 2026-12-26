# Enough Space
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    
    if not data:
        return

    T = int(data[0])
    idx = 1
    
    results = []
    for _ in range(T):
        N = int(data[idx])
        X = int(data[idx+1])
        Y = int(data[idx+2])
        idx += 3
        
        total_size = X * 1 + Y * 2
        if total_size <= N:
            results.append("YES")
        else:
            results.append("NO")
            
    print('\n'.join(results))

if __name__ == '__main__':
    solve()