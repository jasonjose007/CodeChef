# Couple Game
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
    
    for i in range(1, 2 * T + 1, 2):
        G = int(data[i])
        B = int(data[i+1])
        results.append(str(B - G))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()