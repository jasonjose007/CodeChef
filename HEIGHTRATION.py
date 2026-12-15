# Height of Rationals
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    a = int(input_data[0])
    b = int(input_data[1])
    print(max(a, b))

if __name__ == '__main__':
    main()