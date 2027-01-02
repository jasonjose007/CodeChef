# Shopping Change
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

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
        results.append(str(100 - x))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()