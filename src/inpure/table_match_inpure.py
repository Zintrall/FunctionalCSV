import os
import re
import sys

if len(sys.argv) == 2:
    arg_path = os.path.abspath(sys.argv[1])
    if not os.path.isfile(arg_path):
        sys.exit(0)
    file_contents = open(arg_path, "r").read().splitlines()
    table = []
    for item in file_contents:
        table.append(item.split(","))
    values = []
    for type in table[0][1:]:
        values.append(input(f"Enter the {type}: "))
    results = []
    for i in range(1, len(table)):
        mismatches = len(values)
        for a, b in zip(table[i][1:], values):
            found = re.findall(r"\d+(?:\.\d+)?-\d+(?:\.\d+)?", a)
            if len(found) == 1:
                nums = [float(i) for i in found[0].split("-")]
                if min(nums) <= float(b) <= max(nums):
                    mismatches -= 1
            elif a == b:
                mismatches -= 1
        results.append((mismatches, table[i][0]))
    results.sort()
    for result in results[::-1]:
        if result[0] == 0:
            print(f"- {result[1]}: Match")
        else:
            print(
                f"- {result[1]}: {result[0]} mismatch{'es' if result[0] != 1 else ''} found"
            )
