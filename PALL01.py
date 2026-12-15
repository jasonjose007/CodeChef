# The Block Game
# Platform: CodeChef
# Difficulty: Easy
# Topics: Data Structures, Mathematics, Algorithms

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    for i in range(1, T + 1):
        s = input_data[i]
        if s == s[::-1]:
            print("wins")
        else:
            print("loses")

if __name__ == '__main__':
    solve()