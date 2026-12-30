# Healthy Sleep
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts

import sys

def main():
    h = int(sys.stdin.readline())
    if h < 8:
        print("LESS")
    elif h == 8:
        print("PERFECT")
    else:
        print("MORE")

if __name__ == '__main__':
    main()