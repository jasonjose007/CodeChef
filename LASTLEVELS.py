# The Last Levels
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts, Mathematics

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    idx = 1
    
    out = []
    for _ in range(T):
        X = int(input_data[idx])
        Y = int(input_data[idx+1])
        Z = int(input_data[idx+2])
        idx += 3
        
        play_time = X * Y
        breaks = (X - 1) // 3
        total_time = play_time + breaks * Z
        out.append(str(total_time))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()