# Lapindromes
# Platform: CodeChef
# Difficulty: Medium
# Topics: Data Structures, Arrays

import sys
from collections import Counter

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    results = []
    
    for i in range(1, t + 1):
        s = input_data[i]
        n = len(s)
        mid = n // 2
        
        left_half = s[:mid]
        right_half = s[n - mid:]
        
        if Counter(left_half) == Counter(right_half):
            results.append("YES")
        else:
            results.append("NO")
            
    print('\n'.join(results))

if __name__ == '__main__':
    solve()