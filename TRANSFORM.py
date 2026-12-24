# Mario and Transformation
# Platform: CodeChef
# Difficulty: Easy
# Topics: Algorithms

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    results = []
    
    for i in range(1, t + 1):
        x = int(data[i])
        rem = x % 3
        if rem == 1:
            results.append("HUGE")
        elif rem == 2:
            results.append("SMALL")
        else:
            results.append("NORMAL")
            
    print("\n".join(results))

if __name__ == '__main__':
    solve()