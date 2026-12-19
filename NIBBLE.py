# Good Program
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
        N = int(data[i])
        if N % 4 == 0:
            results.append("Good")
        else:
            results.append("Not Good")
            
    print('\n'.join(results))

if __name__ == '__main__':
    solve()