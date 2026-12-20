# Elections in Chefland
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    idx = 1
    
    results = []
    for _ in range(T):
        N = int(input_data[idx])
        X = int(input_data[idx+1])
        idx += 2
        
        count = 0
        for i in range(N):
            if int(input_data[idx + i]) >= X:
                count += 1
        idx += N
        results.append(str(count))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()