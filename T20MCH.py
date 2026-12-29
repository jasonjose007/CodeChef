# Possible Victory
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    line = sys.stdin.readline()
    if not line:
        return
    R, O, C = map(int, line.split())
    
    remaining_overs = 20 - O
    max_possible_score = C + remaining_overs * 36
    
    if max_possible_score > R:
        print("YES")
    else:
        print("NO")

if __name__ == '__main__':
    solve()