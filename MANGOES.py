# The Mango Truck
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
        Z = int(data[idx+2])
        idx += 3
        
        max_mangoes = (Z - Y) // X
        results.append(str(max_mangoes))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()