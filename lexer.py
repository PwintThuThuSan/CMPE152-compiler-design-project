import re

class Token:
    def __init__(self, type, value, line):
        self.type = type
        self.value = value
        self.line = line
    def __repr__(self):
        return f"Token({self.type}, {repr(self.value)}, Line: {self.line})"

class Lexer:
    def __init__(self, code):
        self.code = code
        self.tokens = []
        self.errors = []
        
        self.token_specification = [
            ('NUMBER',   r'\d+'),           # Integer
            ('KEYWORD',  r'\b(if|print)\b'),# Keywords
            ('IDENT',    r'[a-zA-Z_]\w*'),  # Identifiers
            ('OP',       r'==|!=|<=|>=|[+\-*/=><]'), # Operators
            ('PUNCT',    r'[():]'),         # Punctuation
            ('NEWLINE',  r'\n'),            # Line endings
            ('SKIP',     r'[ \t]+'),        # Skip over spaces and tabs
            ('MISMATCH', r'.'),             # Any other character
        ]
        self.tok_regex = '|'.join('(?P<%s>%s)' % pair for pair in self.token_specification)
        
    def tokenize(self):
        line_num = 1
        for mo in re.finditer(self.tok_regex, self.code):
            kind = mo.lastgroup
            value = mo.group()
            if kind == 'NUMBER':
                self.tokens.append(Token(kind, int(value), line_num))
            elif kind in ('KEYWORD', 'IDENT', 'OP', 'PUNCT'):
                self.tokens.append(Token(kind, value, line_num))
            elif kind == 'NEWLINE':
                self.tokens.append(Token(kind, value, line_num))
                line_num += 1
            elif kind == 'SKIP':
                pass
            elif kind == 'MISMATCH':
                self.errors.append(f"Line {line_num}: Lexical Error - Unexpected character '{value}'")
        
        self.tokens.append(Token('EOF', '', line_num))
        
        # Cleanup consecutive newlines to make parsing easier
        filtered = []
        for t in self.tokens:
            if t.type == 'NEWLINE' and (not filtered or filtered[-1].type == 'NEWLINE'):
                continue
            filtered.append(t)
        return filtered, self.errors
