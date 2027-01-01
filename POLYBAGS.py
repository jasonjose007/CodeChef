# Too many items
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

import sys
import math

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    T = int(data[0])
    results = []
    for i in range(1, T + 1):
        N = int(data[i])
        polys = math.ceil(N / 10)
        results.append(str(polys))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()