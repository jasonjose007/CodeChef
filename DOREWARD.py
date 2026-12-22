# Donation Rewards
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
    results = []
    
    for i in range(1, T + 1):
        X = int(data[i])
        if X <= 3:
            results.append("BRONZE")
        elif X <= 6:
            results.append("SILVER")
        else:
            results.append("GOLD")
            
    print('\n'.join(results))

if __name__ == '__main__':
    solve()