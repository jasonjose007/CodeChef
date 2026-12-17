# Overspeeding Fine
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
        if X <= 70:
            results.append("0")
        elif X <= 100:
            results.append("500")
        else:
            results.append("2000")
            
    print('\n'.join(results))

if __name__ == '__main__':
    solve()