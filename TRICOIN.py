# Coins And Triangle
# Platform: CodeChef
# Difficulty: Medium
# Topics: Mathematics, Algorithms, Searching, Binary Search

import sys
import math

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    results = []
    for i in range(1, t + 1):
        n = int(data[i])
        # We need to find the maximum height h such that h * (h + 1) / 2 <= n
        # h^2 + h - 2n <= 0
        # Using the quadratic formula: h = (-1 + sqrt(1 + 8n)) / 2
        h = int((math.isqrt(1 + 8 * n) - 1) // 2)
        results.append(str(h))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()