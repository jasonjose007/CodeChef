# Ciel and Receipt
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics, Algorithms

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    results = []
    
    for i in range(1, t + 1):
        p = int(data[i])
        count = 0
        # The menu prices are powers of 2 from 2^0 (1) to 2^11 (2048).
        # To minimize the number of menus, we should use the greedy approach 
        # by taking the largest possible menu price first.
        for power in range(11, -1, -1):
            price = 1 << power
            if p >= price:
                count += p // price
                p %= price
        results.append(str(count))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()