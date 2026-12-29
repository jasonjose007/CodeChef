# Chef and his Apps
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
    idx = 1
    
    out = []
    for _ in range(T):
        S = int(data[idx])
        X = int(data[idx+1])
        Y = int(data[idx+2])
        Z = int(data[idx+3])
        idx += 4
        
        free_space = S - (X + Y)
        if free_space >= Z:
            out.append(0)
        elif free_space + X >= Z or free_space + Y >= Z:
            out.append(1)
        else:
            out.append(2)
            
    print('\n'.join(map(str, out)))

if __name__ == '__main__':
    solve()