# Bob at the Bank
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
    
    idx = 1
    for _ in range(T):
        W = int(data[idx])
        X = int(data[idx+1])
        Y = int(data[idx+2])
        Z = int(data[idx+3])
        idx += 4
        
        final_balance = W + (X - Y) * Z
        results.append(str(final_balance))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()