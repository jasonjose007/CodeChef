# The Three Topics
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts

import sys

def main():
    tokens = sys.stdin.read().split()
    if not tokens:
        return
    for i in range(0, len(tokens), 4):
        a = int(tokens[i])
        b = int(tokens[i+1])
        c = int(tokens[i+2])
        x = int(tokens[i+3])
        if x == a or x == b or x == c:
            print("Yes")
        else:
            print("No")

if __name__ == '__main__':
    main()