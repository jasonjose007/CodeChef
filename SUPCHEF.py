# The Preparations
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
    results = []
    
    idx = 1
    for _ in range(T):
        M = int(data[idx])
        N = int(data[idx+1])
        K = int(data[idx+2])
        idx += 3
        
        total_time = N * K
        if total_time < M:
            results.append("YES")
        else:
            results.append("NO")
            
    print('\n'.join(results))

if __name__ == '__main__':
    solve()