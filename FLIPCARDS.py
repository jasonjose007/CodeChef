# Flip the cards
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
        N = int(data[idx])
        X = int(data[idx+1])
        idx += 2
        
        # We can either make all cards face-down (by flipping all X face-up cards)
        # or make all cards face-up (by flipping all N - X face-down cards).
        # The minimum number of operations is simply the minimum of these two values.
        ans = min(X, N - X)
        results.append(str(ans))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()