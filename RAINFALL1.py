# Rain in Chefland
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
        if X < 3:
            results.append("LIGHT")
        elif X < 7:
            results.append("MODERATE")
        else:
            results.append("HEAVY")
            
    print('\n'.join(results))

if __name__ == '__main__':
    solve()