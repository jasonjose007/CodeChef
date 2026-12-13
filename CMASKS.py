# Chef and Masks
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
        X = int(data[idx])
        Y = int(data[idx+1])
        idx += 2
        
        cost_disposable = 100 * X
        cost_cloth = 10 * Y
        
        if cost_cloth <= cost_disposable:
            results.append("Cloth")
        else:
            results.append("Disposable")
            
    print('\n'.join(results))

if __name__ == '__main__':
    solve()