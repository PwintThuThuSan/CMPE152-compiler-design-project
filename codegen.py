from mini_parser import AssignNode, PrintNode, IfNode, BinOpNode, NumberNode, IdentNode

class CodeGen:
    def __init__(self):
        self.instructions = []
        self.temp_count = 0
        self.label_count = 0

    def new_temp(self):
        t = f"t{self.temp_count}"
        self.temp_count += 1
        return t

    def new_label(self):
        l = f"L{self.label_count}"
        self.label_count += 1
        return l

    def generate(self, statements):
        for stmt in statements:
            self.gen_statement(stmt)
        return self.instructions

    def gen_statement(self, node):
        if isinstance(node, AssignNode):
            res = self.gen_expression(node.value)
            self.instructions.append(f"MOV {node.name}, {res}")
        elif isinstance(node, PrintNode):
            res = self.gen_expression(node.expr)
            self.instructions.append(f"PUSH {res}")
            self.instructions.append(f"CALL print")
        elif isinstance(node, IfNode):
            res = self.gen_expression(node.condition)
            label_end = self.new_label()
            self.instructions.append(f"CMP {res}, 0")
            self.instructions.append(f"JE {label_end}")
            for stmt in node.body:
                self.gen_statement(stmt)
            self.instructions.append(f"{label_end}:")

    def gen_expression(self, node):
        if isinstance(node, NumberNode):
            return str(node.value)
        elif isinstance(node, IdentNode):
            return node.name
        elif isinstance(node, BinOpNode):
            left = self.gen_expression(node.left)
            right = self.gen_expression(node.right)
            temp = self.new_temp()
            self.instructions.append(f"MOV {temp}, {left}")
            if node.op == '+': self.instructions.append(f"ADD {temp}, {right}")
            elif node.op == '-': self.instructions.append(f"SUB {temp}, {right}")
            elif node.op == '*': self.instructions.append(f"MUL {temp}, {right}")
            elif node.op == '/': self.instructions.append(f"DIV {temp}, {right}")
            elif node.op == '>': 
                self.instructions.append(f"CMP {temp}, {right}")
                self.instructions.append(f"SETG {temp}")
            elif node.op == '<': 
                self.instructions.append(f"CMP {temp}, {right}")
                self.instructions.append(f"SETL {temp}")
            elif node.op == '==':
                self.instructions.append(f"CMP {temp}, {right}")
                self.instructions.append(f"SETE {temp}")
            return temp
