# Sasta Shark Tank
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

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
        A = int(data[idx])
        B = int(data[idx+1])
        idx += 2
        
        val1 = A * 10
        val2 = B * 5
        
        if val1 > val2:
            results.append("FIRST")
        elif val2 > val1:
            results.append("SECOND")
        else:
            results.append("ANY")
            
    print('\n'.join(results))

if __name__ == '__main__':
    solve()