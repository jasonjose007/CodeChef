# Chef and Candies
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
        N = int(data[idx])
        X = int(data[idx+1])
        idx += 2
        
        if X >= N:
            results.append(0)
        else:
            needed = N - X
            packets = math.ceil(needed / 4)
            results.append(packets)
            
    for r in results:
        print(r)

if __name__ == '__main__':
    solve()