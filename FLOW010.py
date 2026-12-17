# Id and Ship
# Platform: CodeChef
# Difficulty: Easy
# Topics: Special, Basic Programming Concepts

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    results = []
    
    for i in range(1, T + 1):
        if i >= len(input_data):
            break
        char = input_data[i]
        if char == 'B' or char == 'b':
            results.append("BattleShip")
        elif char == 'C' or char == 'c':
            results.append("Cruiser")
        elif char == 'D' or char == 'd':
            results.append("Destroyer")
        elif char == 'F' or char == 'f':
            results.append("Frigate")
            
    print('\n'.join(results))

if __name__ == '__main__':
    solve()