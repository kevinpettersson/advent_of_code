import sys
import importlib
from year2026.day01 import solution as day01

def main():

    for day in range(1):

        with open("./year2026/day01/input.txt") as f:
            data = f.read().splitlines()

        print("Day 01:")
        print("Part 1:", day01.part1(data))
        print("Part 2:", day01.part2(data), "\n")

main()

    
