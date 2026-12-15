# Sale Season
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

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
        if X <= 100:
            discount = 0
        elif X <= 1000:
            discount = 25
        elif X <= 5000:
            discount = 100
        else:
            discount = 500
        
        results.append(str(X - discount))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()