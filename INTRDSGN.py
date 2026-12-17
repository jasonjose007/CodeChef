# Interior Design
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
        X1 = int(data[idx])
        Y1 = int(data[idx+1])
        X2 = int(data[idx+2])
        Y2 = int(data[idx+3])
        idx += 4
        
        cost1 = X1 + Y1
        cost2 = X2 + Y2
        
        results.append(str(min(cost1, cost2)))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()