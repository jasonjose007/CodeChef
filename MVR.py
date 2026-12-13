# Messi vs Ronaldo
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    A = int(input_data[0])
    B = int(input_data[1])
    X = int(input_data[2])
    Y = int(input_data[3])
    
    messi_points = 2 * A + B
    ronaldo_points = 2 * X + Y
    
    if messi_points > ronaldo_points:
        print("Messi")
    elif ronaldo_points > messi_points:
        print("Ronaldo")
    else:
        print("Equal")

if __name__ == '__main__':
    main()