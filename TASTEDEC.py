# Tasty Decisions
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
    
    for _ in range(T):
        X = int(data[idx])
        Y = int(data[idx+1])
        idx += 2
        
        chocolate_tastiness = 2 * X
        candy_tastiness = 5 * Y
        
        if chocolate_tastiness > candy_tastiness:
            print("Chocolate")
        elif candy_tastiness > chocolate_tastiness:
            print("Candy")
        else:
            print("Either")

if __name__ == '__main__':
    solve()