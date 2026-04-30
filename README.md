# CMPE 152 Compiler Design Project

This repository contains a functional Mini-Python Compiler designed and implemented in Python. It includes a Lexical Analyzer (Tokenizer), a Recursive Descent Parser (Abstract Syntax Tree generator), and a Code Generator (simulated Assembly).

## Requirements

- Python 3.6 or higher.

## How to Run

1. Clone the repository or download the source code.
2. Navigate to the project directory.
3. Run the main file using Python:
   ```bash
   python main.py
   ```

## What It Will Show

When you run `main.py`, the compiler will sequentially run three predefined test cases and output the results directly to the terminal:

1. **Test Case 1 (Valid Arithmetic):** 
   - Compiles variable assignments and math operations.
   - Shows the generated pseudo-assembly code (e.g., `MOV`, `ADD`, `MUL`, `CALL print`).
2. **Test Case 2 (Syntax Error Handling):**
   - Attempts to compile malformed code.
   - Shows precisely where the compilation fails and reports the syntax error with the corresponding line number.
3. **Test Case 3 (Control Flow):**
   - Compiles a program with an `if` statement and comparison operators.
   - Shows the generated assembly code, including logical jumps and condition evaluations (e.g., `CMP`, `JE`).
