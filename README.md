# FunctionalCSV

This repository is a small experiment where I tried to make functional programming in Python. The goal was to explore how much of a simple task could be written in a pure functional style, and to see the difference between pure and impure approaches.

## What is this project?

FunctionalCSV contains two Python programs, each designed to process CSV files in different ways. Both programs have been written with a focus on functional programming concepts, such as pure functions, recursion, and minimizing side effects.

---

## Programs Explained

### `decision_tree.py`

**Purpose:**  
Guides you through a decision tree based on a CSV file you provide.

**How it works:**  
- Run the program and pass the path to your decision tree CSV file as an argument.
- The program will read the CSV and interactively guide you through the decision process, asking questions and following branches based on your answers.

**CSV Format:**  
- Each row represents a step in the decision tree.
- The format is:
  1. `statement`, `next_step_if_true`, `next_step_if_false`
     - For example: `Is it raining?,2,3`
  2. For multiple statements: `statement_1`, `statement_2`, `next_step_if_1`, `next_step_if_2`
     - For example: `Is it sunny?,Is it cloudy?,4,5`
  3. Leaf nodes (final answers) can just be a statement or result.
     - For example: `You should bring an umbrella.`

**Example Usage:**  
```bash
python src/decision_tree.py examples/example_tree.csv
```

---

### `table_match.py`

**Purpose:**  
Compares user-provided values to rows in a CSV table and reports which rows match your input.

**How it works:**  
- Run the program and pass the path to your table CSV file as an argument.
- The program will ask you to enter a value for each column in the table.
- After you provide your answers, it will compare your input to each row and report which rows match and which have mismatches.

**CSV Format:**  
- The first row should be a header, with the first column as a label and the remaining columns as prompts.
- Each subsequent row represents a data entry to compare against your input.

**Example Usage:**  
```bash
python src/table_match.py examples/example_table.csv
```
```bash
python src/table_match.py examples/example_table_complex.csv
```
---

## Functional Programming Notes

- **Pure Functions:**  
  Most of the core logic in both programs is written as pure functions. These functions take inputs and return outputs without modifying global state or performing I/O.
- **Impure Parts:**  
  User interaction (`input()`), file reading, and printing results are kept in small, isolated sections of the code.
- **Recursion:**  
  Many list-processing tasks are implemented using recursion instead of loops (which are inpure), to practice functional style.
