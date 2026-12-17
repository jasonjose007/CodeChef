# Air Quality Index
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts

import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    x = int(input_data[0])
    if x < 100:
        print("YES")
    else:
        print("NO")

if __name__ == '__main__':
    main()