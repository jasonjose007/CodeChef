# Fill the Bucket
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics, Basic Math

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
        K = int(data[idx])
        X = int(data[idx+1])
        idx += 2
        
        results.append(str(K - X))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()