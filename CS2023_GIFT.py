# The Gift
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    X = int(input_data[0])
    N = int(input_data[1])
    M = int(input_data[2])

    if X + M >= N:
        print("YES")
    else:
        print("NO")

if __name__ == '__main__':
    main()