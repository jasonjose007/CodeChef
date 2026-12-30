# Chef Fantasy 11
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
    
    for i in range(1, T + 1):
        N = int(data[i])
        # We need to choose 1 captain and 1 vice-captain from N players.
        # This is equivalent to choosing an ordered pair of 2 distinct players from N.
        # Number of ways = N * (N - 1)
        ans = N * (N - 1)
        results.append(str(ans))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()