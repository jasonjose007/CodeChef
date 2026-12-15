# Packaging Cupcakes
# Platform: CodeChef
# Difficulty: Medium
# Topics: Mathematics, Basic Math

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    results = []
    for i in range(1, t + 1):
        n = int(data[i])
        results.append(str(n // 2 + 1))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()