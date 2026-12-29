# World Chess Championship
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics, Algorithms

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
        X = int(data[idx])
        S = data[idx+1]
        idx += 2
        
        carlsen_points = 0
        chef_points = 0
        
        for char in S:
            if char == 'C':
                carlsen_points += 2
            elif char == 'N':
                chef_points += 2
            else:
                carlsen_points += 1
                chef_points += 1
                
        if carlsen_points > chef_points:
            out.append(str(60 * X))
        elif chef_points > carlsen_points:
            out.append(str(40 * X))
        else:
            out.append(str(55 * X))
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()