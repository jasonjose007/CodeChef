# Reach fast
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
    
    idx = 1
    for _ in range(T):
        A = int(data[idx])
        B = int(data[idx+1])
        K = int(data[idx+2])
        idx += 3
        
        diff = abs(A - B)
        steps = math.ceil(diff / K)
        results.append(str(steps))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()