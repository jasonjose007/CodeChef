# Minimum number of coins
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics, Modular Arithmetic, Basic Math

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
        
        if X % 5 != 0:
            results.append("-1")
        else:
            # We want to minimize the number of coins.
            # Since we have 5 and 10 rupee coins, we should use as many 10 rupee coins as possible.
            tens = X // 10
            remainder = X % 10
            fives = remainder // 5
            results.append(str(tens + fives))
            
    print('\n'.join(results))

if __name__ == '__main__':
    solve()