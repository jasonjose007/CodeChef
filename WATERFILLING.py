# Water Filling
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
    
    idx = 1
    for _ in range(T):
        b1 = int(data[idx])
        b2 = int(data[idx+1])
        b3 = int(data[idx+2])
        idx += 3
        
        empty_count = (b1 == 0) + (b2 == 0) + (b3 == 0)
        
        if empty_count >= 2:
            results.append("Water filling time")
        else:
            results.append("Not now")
            
    print('\n'.join(results))

if __name__ == '__main__':
    solve()