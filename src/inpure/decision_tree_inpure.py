import os
import sys


def getChoice():
    choice = 0
    while choice not in ["1", "2"]:
        choice = input("Enter your choice: ")
    return int(choice)


if len(sys.argv) == 2:
    arg_path = os.path.abspath(sys.argv[1])
    if not os.path.isfile(arg_path):
        sys.exit(0)
    file_contents = open(arg_path, "r").read().splitlines()
    lines = []
    for item in file_contents:
        lines.append(item.split(","))
    i = 0
    line = lines[0]
    while len(line) >= 3:
        if len(line) == 4:
            print(f"1. {line[0]}")
            print(f"2. {line[1]}")
            i = int(line[2 if getChoice() == 1 else 3]) - 1
        else:
            print(line[0])
            print("1. True")
            print("2. False")
            i = int(line[1 if getChoice() == 1 else 2]) - 1
        line = lines[i]
    print(f"It is {line[0]}")
