# Car Trip
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    for i in range(1, T + 1):
        X = int(input_data[i])
        effective_km = max(X, 300)
        print(effective_km * 10)

if __name__ == '__main__':
    main()