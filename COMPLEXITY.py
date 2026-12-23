# Time Complexity
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    results = []
    
    for i in range(1, 2 * t + 1, 2):
        x = int(data[i])
        y = int(data[i+1])
        
        if x > y:
            results.append("YES")
        else:
            results.append("NO")
            
    print("\n".join(results))

if __name__ == '__main__':
    solve()