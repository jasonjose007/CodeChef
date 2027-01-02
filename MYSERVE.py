# It is My Serve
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
    idx = 1
    out = []
    
    for _ in range(t):
        p = int(data[idx])
        q = int(data[idx+1])
        idx += 2
        
        total_points = p + q
        serve_turn = (total_points // 2) % 2
        
        if serve_turn == 0:
            out.append("Alice")
        else:
            out.append("Bob")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()