# Chef and Races
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    idx = 1
    
    out = []
    for _ in range(t):
        x = int(input_data[idx])
        y = int(input_data[idx+1])
        a = int(input_data[idx+2])
        b = int(input_data[idx+3])
        idx += 4
        
        gold = 0
        if x != a and x != b:
            gold += 1
        if y != a and y != b:
            gold += 1
        out.append(str(gold))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()