# Speed Limit Test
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
        X = int(data[idx+1])
        B = int(data[idx+2])
        Y = int(data[idx+3])
        idx += 4
        
        speed_alice = A / X
        speed_bob = B / Y
        
        if speed_alice > speed_bob:
            out.append("Alice")
        elif speed_bob > speed_alice:
            out.append("Bob")
        else:
            out.append("Equal")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()