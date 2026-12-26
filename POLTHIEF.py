# Police and Thief
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    out = []
    
    idx = 1
    for _ in range(t):
        x = int(data[idx])
        y = int(data[idx+1])
        idx += 2
        
        if x <= y:
            out.append(str(y - x))
        else:
            rel_dist = x - y
            rel_speed = 2 - 1
            out.append(str(rel_dist // rel_speed))
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()