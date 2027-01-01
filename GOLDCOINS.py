# Gold Coins 101
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts

import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    A = int(input_data[0])
    B = int(input_data[1])
    X = int(input_data[2])
    Y = int(input_data[3])

    if X > Y:
        print(A)
    else:
        print(B)

if __name__ == '__main__':
    main()