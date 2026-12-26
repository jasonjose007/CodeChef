# Mario and Bullet
# Platform: CodeChef
# Difficulty: Easy
# Topics: Special, Mathematics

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
        
        # Time taken for the bullet to reach the goomba
        travel_time = Y // X
        
        # We want travel_time + delay >= Z
        # Therefore, delay >= Z - travel_time
        # Since delay must be at least 0 (we can't shoot in the past), 
        # minimum delay is max(0, Z - travel_time)
        
        delay = max(0, Z - travel_time)
        results.append(str(delay))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()