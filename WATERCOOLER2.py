# The Cooler Dilemma 2
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics, Basic Math

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    results = []
    
    idx = 1
    for _ in range(t):
        x = int(data[idx])
        y = int(data[idx+1])
        idx += 2
        
        if y % x == 0:
            ans = (y // x) - 1
        else:
            ans = y // x
            
        if ans < 0:
            ans = 0
            
        results.append(str(ans))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()