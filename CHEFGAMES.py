# Chefland Games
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
        r1, r2, r3, r4 = map(int, data[4 * (i - 1) + 1 : 4 * i + 1])
        if r1 == 0 and r2 == 0 and r3 == 0 and r4 == 0:
            results.append("IN")
        else:
            results.append("OUT")
            
    print("\n".join(results))

if __name__ == '__main__':
    solve()