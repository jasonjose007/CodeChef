# Instagram
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    results = []
    
    idx = 1
    for _ in range(T):
        X = int(input_data[idx])
        Y = int(input_data[idx+1])
        idx += 2
        
        if X > 10 * Y:
            results.append("YES")
        else:
            results.append("NO")
            
    print('\n'.join(results))

if __name__ == '__main__':
    solve()