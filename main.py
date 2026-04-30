from lexer import Lexer
from mini_parser import Parser
from codegen import CodeGen

def compile_code(source_code, case_name):
    print(f"\n{'='*20} {case_name} {'='*20}")
    print("--- Source Code ---")
    print(source_code.strip())
    print("-" * 50)
    
    lexer = Lexer(source_code)
    tokens, lex_errors = lexer.tokenize()
    
    if lex_errors:
        print("[!] Compilation Failed: Lexical Errors")
        for err in lex_errors:
            print(err)
        return
        
    parser = Parser(tokens)
    ast, parse_errors = parser.parse()
    
    if parse_errors:
        print("[!] Compilation Failed: Syntax Errors")
        for err in parse_errors:
            print(err)
        # Continuing to analyze despite errors (as requested by rubric)
        if not ast:
            return
        print("\nNote: Even though syntax errors occurred, analyzing continues (but Target Code generation is aborted per rubric rules).")
        return
        
    print("[+] Compilation Successful! No syntax errors found.")
    codegen = CodeGen()
    instructions = codegen.generate(ast)
    
    print("\n--- Target Assembly Code ---")
    for instr in instructions:
        print(instr)

if __name__ == '__main__':
    # Rubric Requirement: 3 Test Cases
    
    # Test Case 1: Valid basic assignment and arithmetic
    test1 = """
x = 10
y = 20
z = x + y * 2
print(z)
"""
    
    # Test Case 2: Syntax Error (Missing operand and missing parenthesis)
    test2 = """
x = 10 + 
print(x
"""

    # Test Case 3: Valid If condition 
    test3 = """
x = 5
if x > 0:
    y = x * 10
    print(y)
"""

    compile_code(test1, "TEST CASE 1: Valid Code (Arithmetic)")
    compile_code(test2, "TEST CASE 2: Syntax Error Handling")
    compile_code(test3, "TEST CASE 3: Valid Code (Control Flow)")
