# Building Race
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
    idx = 1
    
    out = []
    for _ in range(T):
        A = int(data[idx])
        B = int(data[idx+1])
        X = int(data[idx+2])
        Y = int(data[idx+3])
        idx += 4
        
        time_chef = A / X
        time_chefina = B / Y
        
        if time_chef < time_chefina:
            out.append("Chef")
        elif time_chefina < time_chef:
            out.append("Chefina")
        else:
            out.append("Both")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()