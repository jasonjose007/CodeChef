# Too many Floors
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
    
    for i in range(1, 2 * T + 1, 2):
        X = int(data[i])
        Y = int(data[i+1])
        
        floor_X = (X - 1) // 10 + 1
        floor_Y = (Y - 1) // 10 + 1
        
        results.append(str(abs(floor_X - floor_Y)))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()