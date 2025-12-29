import os
import sys

# Pure part


def decision(lines, i=0):
    if len(lines) > i:
        line = lines[i]
        if len(line) >= 3:
            if len(line) == 3:
                print(line[0])
                print("1. True")
                print("2. False")
                i = int(line[1 if getChoice() == 1 else 2]) - 1
            else:
                print(f"1. {line[0]}")
                print(f"2. {line[1]}")
                i = int(line[2 if getChoice() == 1 else 3]) - 1
            return decision(lines, i)
        else:
            return line[0]


def splitStringInArray(lines, i=0):
    if len(lines) > i:
        currentline = lines[i].split(",")
        return [currentline] + splitStringInArray(lines, i + 1)
    return []


# Inpure part


def getChoice():
    choice = input("Enter your choice: ")
    if choice in ["1", "2"]:
        return int(choice)
    return getChoice()


if len(sys.argv) == 2:
    arg_path = os.path.abspath(sys.argv[1])
    if not os.path.isfile(arg_path):
        sys.exit(0)
    file_contents = open(arg_path, "r").read().splitlines()
    print(f"It is {decision(splitStringInArray(file_contents))}")
