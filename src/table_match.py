import os
import re
import sys

# Pure part


def splitStringInArray(lines, i=0):
    if len(lines) > i:
        currentline = lines[i].split(",")
        return [currentline] + splitStringInArray(lines, i + 1)
    return []


def findMismatchesInLine(line, values, i=0):
    if len(line) > i and len(values) > i:
        found = re.findall(r"\d+(?:\.\d+)?-\d+(?:\.\d+)?", line[i])
        if len(found) == 1:
            nums_array = found[0].split("-")
            nums = [float(nums_array[0]), float(nums_array[1])]
            if min(nums) <= float(values[i]) <= max(nums):
                return 0 + findMismatchesInLine(line, values, i + 1)
        elif line[i] == values[i]:
            return 0 + findMismatchesInLine(line, values, i + 1)
        return 1 + findMismatchesInLine(line, values, i + 1)
    return 0


def findMismatchesInLines(lines, values, i=0):
    if len(lines) > i:
        return [
            (findMismatchesInLine(lines[i][1:], values), lines[i][0])
        ] + findMismatchesInLines(lines, values, i + 1)
    return []


def formatFoundMismatches(lines, i=0):
    if len(lines) > i:
        line = lines[i]
        if line[0] == 0:
            return f"- {line[1]}: Match\n" + formatFoundMismatches(lines, i + 1)
        else:
            return (
                f"- {line[1]}: {line[0]} mismatch{'es' if line[0] != 1 else ''} found\n"
                + formatFoundMismatches(lines, i + 1)
            )
    return ""


# Impure part


def askForValues(line, i=0):
    if len(line) > i:
        answear = input(f"Enter the {line[i]}: ")
        return [answear] + askForValues(line, i + 1)
    return []


if len(sys.argv) == 2:
    arg_path = os.path.abspath(sys.argv[1])
    if not os.path.isfile(arg_path):
        sys.exit(0)
    file_contents = open(arg_path, "r").read().splitlines()
    list = splitStringInArray(file_contents)
    print(
        formatFoundMismatches(
            sorted(findMismatchesInLines(list[1:], askForValues(list[0][1:])))[::-1]
        )[:-1]
    )
