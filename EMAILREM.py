# Email Reminders
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics, Basic Math

import sys

def main():
    line = sys.stdin.readline()
    if not line:
        return
    N, U = map(int, line.split())
    print(N - U)

if __name__ == '__main__':
    main()