# Car or Bike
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
        X = int(data[idx])
        Y = int(data[idx+1])
        idx += 2
        
        if X < Y:
            out.append("BIKE")
        elif Y < X:
            out.append("CAR")
        else:
            out.append("SAME")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()