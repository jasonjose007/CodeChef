# Chef and Remissness
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics, Basic Math, Algorithms, Constructive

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
        a = int(data[idx])
        b = int(data[idx+1])
        idx += 2
        
        min_entries = max(a, b)
        max_entries = a + b
        
        results.append(f"{min_entries} {max_entries}")
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()