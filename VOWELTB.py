# Is it a VOWEL or CONSONANT
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts, Algorithms

import sys

def solve():
    c = sys.stdin.readline().strip()
    if not c:
        return
    if c in {'A', 'E', 'I', 'O', 'U'}:
        print("Vowel")
    else:
        print("Consonant")

if __name__ == '__main__':
    solve()