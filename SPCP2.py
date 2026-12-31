# Airlines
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
        X = int(data[idx])
        N = int(data[idx+1])
        idx += 2
        
        current_capacity = X * 100
        if current_capacity >= N:
            out.append(0)
        else:
            remaining_passengers = N - current_capacity
            # Each new plane can carry 100 passengers
            # We need ceil(remaining_passengers / 100)
            planes_needed = (remaining_passengers + 99) // 100
            out.append(planes_needed)
            
    print('\n'.join(map(str, out)))

if __name__ == '__main__':
    solve()