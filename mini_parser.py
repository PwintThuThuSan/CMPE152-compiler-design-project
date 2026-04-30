# AST Nodes
class ASTNode: pass
class NumberNode(ASTNode):
    def __init__(self, value): self.value = value
class IdentNode(ASTNode):
    def __init__(self, name): self.name = name
class BinOpNode(ASTNode):
    def __init__(self, left, op, right):
        self.left = left; self.op = op; self.right = right
class AssignNode(ASTNode):
    def __init__(self, name, value):
        self.name = name; self.value = value
class PrintNode(ASTNode):
    def __init__(self, expr): self.expr = expr
class IfNode(ASTNode):
    def __init__(self, condition, body):
        self.condition = condition; self.body = body

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.errors = []
        
    def current_token(self):
        if self.pos < len(self.tokens): return self.tokens[self.pos]
        return self.tokens[-1]
        
    def consume(self, expected_type=None, expected_value=None):
        tok = self.current_token()
        if expected_type and tok.type != expected_type:
            self.errors.append(f"Line {tok.line}: Syntax Error - Expected {expected_type}, got {tok.type} ('{tok.value}')")
            self.pos += 1
            return None
        if expected_value and tok.value != expected_value:
            self.errors.append(f"Line {tok.line}: Syntax Error - Expected '{expected_value}', got '{tok.value}'")
            self.pos += 1
            return None
        self.pos += 1
        return tok

    def parse(self):
        statements = []
        while self.current_token().type != 'EOF':
            if self.current_token().type == 'NEWLINE':
                self.consume('NEWLINE')
                continue
            stmt = self.parse_statement()
            if stmt: statements.append(stmt)
            else:
                # Error recovery: skip to next newline
                while self.current_token().type not in ('NEWLINE', 'EOF'):
                    self.pos += 1
        return statements, self.errors
        
    def parse_statement(self):
        tok = self.current_token()
        if tok.type == 'IDENT':
            return self.parse_assignment()
        elif tok.type == 'KEYWORD' and tok.value == 'print':
            return self.parse_print()
        elif tok.type == 'KEYWORD' and tok.value == 'if':
            return self.parse_if()
        else:
            self.errors.append(f"Line {tok.line}: Syntax Error - Invalid statement starting with '{tok.value}'")
            self.pos += 1
            return None

    def parse_assignment(self):
        ident = self.consume('IDENT')
        if not ident: return None
        if not self.consume('OP', '='): return None
        expr = self.parse_expression()
        return AssignNode(ident.value, expr) if expr else None
        
    def parse_print(self):
        self.consume('KEYWORD', 'print')
        if not self.consume('PUNCT', '('): return None
        expr = self.parse_expression()
        if not self.consume('PUNCT', ')'): return None
        return PrintNode(expr) if expr else None
        
    def parse_if(self):
        self.consume('KEYWORD', 'if')
        condition = self.parse_expression()
        if not self.consume('PUNCT', ':'): return None
        if self.current_token().type == 'NEWLINE':
            self.consume('NEWLINE')
        
        body = []
        while self.current_token().type in ('IDENT', 'KEYWORD'):
            stmt = self.parse_statement()
            if stmt: body.append(stmt)
            if self.current_token().type == 'NEWLINE':
                self.consume('NEWLINE')
            else: break
        return IfNode(condition, body) if condition and body else None

    def parse_expression(self):
        left = self.parse_term()
        if not left: return None
        while self.current_token().type == 'OP' and self.current_token().value in ('+', '-', '==', '>', '<'):
            op = self.consume('OP').value
            right = self.parse_term()
            if not right: return None
            left = BinOpNode(left, op, right)
        return left
        
    def parse_term(self):
        left = self.parse_factor()
        if not left: return None
        while self.current_token().type == 'OP' and self.current_token().value in ('*', '/'):
            op = self.consume('OP').value
            right = self.parse_factor()
            if not right: return None
            left = BinOpNode(left, op, right)
        return left

    def parse_factor(self):
        tok = self.current_token()
        if tok.type == 'NUMBER':
            self.consume('NUMBER')
            return NumberNode(tok.value)
        elif tok.type == 'IDENT':
            self.consume('IDENT')
            return IdentNode(tok.value)
        elif tok.type == 'PUNCT' and tok.value == '(':
            self.consume('PUNCT', '(')
            expr = self.parse_expression()
            self.consume('PUNCT', ')')
            return expr
        else:
            self.errors.append(f"Line {tok.line}: Syntax Error - Expected number or identifier, got '{tok.value}'")
            self.pos += 1
            return None
