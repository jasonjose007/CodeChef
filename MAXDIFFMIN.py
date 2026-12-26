# Max minus Min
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
    results = []
    
    idx = 1
    for _ in range(T):
        A = int(data[idx])
        B = int(data[idx+1])
        C = int(data[idx+2])
        idx += 3
        
        max_val = max(A, B, C)
        min_val = min(A, B, C)
        results.append(str(max_val - min_val))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()