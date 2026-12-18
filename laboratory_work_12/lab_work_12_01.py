from dataclasses import dataclass, field

@dataclass
class Number:
    value: int | float

@dataclass
class Variable:
    name: str

@dataclass
class BinOp:
    op: str
    left: object
    right: object

@dataclass
class Assign:
    name: str
    expr: object

@dataclass
class Print:
    expr: object

@dataclass
class If:
    condition: object
    then_body: list = field(default_factory=list)
    else_body: list = field(default_factory=list)

@dataclass
class While:
    condition: object
    body: list = field(default_factory=list)


@dataclass
class Instruction:
    op: str
    arg: int | None = None


class Compiler:
    JUMPS = {"JUMP_FWD", "JUMP_IF_FALSE", "LOOP"}
    UNCONDITIONAL = {"JUMP_FWD", "LOOP"}

    def __init__(self):
        self.code = []          # список Instruction
        self.consts = []        # пул констант
        self.names = {}         # имя -> индекс переменной

    def emit(self, op, arg=None):
        self.code.append(Instruction(op, arg))
        return len(self.code) - 1

    def const_index(self, value):
        if value not in self.consts:
            self.consts.append(value)
        return self.consts.index(value)

    def var_index(self, name):
        if name not in self.names:
            self.names[name] = len(self.names)
        return self.names[name]

    def compile_expr(self, node):
        match node:
            case Number(value):
                self.emit("LOAD_CONST", self.const_index(value))
            case Variable(name):
                self.emit("LOAD_VAR", self.var_index(name))
            case BinOp(op, left, right):
                self.compile_expr(left)
                self.compile_expr(right)
                self.emit({"+": "ADD", "-": "SUB", "*": "MUL", "/": "DIV",
                           "==": "EQ", "<": "LT"}[op])
            case _:
                raise TypeError(f"неизвестный узел: {node!r}")

    def compile_stmt(self, node):
        match node:
            case Assign(name, expr):
                self.compile_expr(expr)
                self.emit("STORE_VAR", self.var_index(name))
            case Print(expr):
                self.compile_expr(expr)
                self.emit("PRINT")
            case If(condition, then_body, else_body):
                self.compile_expr(condition)
                patch_then = self.emit("JUMP_IF_FALSE")
                for st in then_body:
                    self.compile_stmt(st)
                patch_end = self.emit("JUMP_FWD")
                self.code[patch_then].arg = len(self.code)   # патч №1
                for st in else_body:
                    self.compile_stmt(st)
                self.code[patch_end].arg = len(self.code)    # патч №2
            case While(condition, body):
                loop_start = len(self.code)
                self.compile_expr(condition)
                patch_exit = self.emit("JUMP_IF_FALSE")
                for st in body:
                    self.compile_stmt(st)
                self.emit("LOOP", loop_start)
                self.code[patch_exit].arg = len(self.code)
            case _:
                raise TypeError(f"неизвестный оператор: {node!r}")


    def optimize(self):
        def resolve(target):
            while (target < len(self.code)
                   and self.code[target].op in self.UNCONDITIONAL):
                target = self.code[target].arg
            return target

        for instr in self.code:
            if instr.op in self.JUMPS:
                instr.arg = resolve(instr.arg)

        # Правило 2: убрать JUMP_FWD, прыгающий на следующую инструкцию
        keep = [i for i, ins in enumerate(self.code)
                if not (ins.op == "JUMP_FWD" and ins.arg == i + 1)]
        if len(keep) == len(self.code):
            return
        new_index = {old: new for new, old in enumerate(keep)}
        new_index[len(self.code)] = len(keep)
        self.code = [self.code[i] for i in keep]
        for instr in self.code:
            if instr.op in self.JUMPS:
                instr.arg = new_index[instr.arg]



def run(compiler, stats=False):
    stack = []
    variables = [None] * len(compiler.names)
    code = compiler.code
    ip = 0
    executed = 0
    while ip < len(code):
        instr = code[ip]
        ip += 1
        executed += 1
        op, arg = instr.op, instr.arg
        match op:
            case "LOAD_CONST":
                stack.append(compiler.consts[arg])
            case "LOAD_VAR":
                stack.append(variables[arg])
            case "STORE_VAR":
                variables[arg] = stack.pop()
            case "ADD" | "SUB" | "MUL" | "DIV":
                right = stack.pop()          
                left = stack.pop()
                stack.append({"ADD": left + right, "SUB": left - right,
                              "MUL": left * right, "DIV": left / right}[op])
            case "UMINUS":
                stack.append(-stack.pop())
            case "EQ" | "LT":
                right = stack.pop()
                left = stack.pop()
                stack.append(left == right if op == "EQ" else left < right)
            case "JUMP_IF_FALSE":
                if not stack.pop():
                    ip = arg
            case "JUMP_FWD" | "LOOP":
                ip = arg
            case "PRINT":
                print(stack.pop())
            case "HALT":
                break
            case _:
                raise RuntimeError(f"неизвестная инструкция: {op}")
    if stack:                                
        raise RuntimeError(f"стек не пуст после HALT: {stack}")
    return executed if stats else None


def disasm(compiler):
    names = list(compiler.names)
    lines = []
    for i, ins in enumerate(compiler.code):
        arg = "" if ins.arg is None else str(ins.arg)
        comment = ""
        if ins.op == "LOAD_CONST":
            comment = f"; {compiler.consts[ins.arg]}"
        elif ins.op in ("LOAD_VAR", "STORE_VAR"):
            comment = f"; {names[ins.arg]}"
        lines.append(f"{i:2d}  {ins.op:<13}{arg:<4}{comment}")
    return "\n".join(lines)


if __name__ == "__main__":
    ref = [Assign("x", Number(3)),
           Print(BinOp("+", BinOp("*", Variable("x"), Variable("x")), Number(1)))]
    c = Compiler()
    for st in ref:
        c.compile_stmt(st)
    c.emit("HALT")
    print("Эталонный листинг:")
    print(disasm(c))
    print("Исполнение:", end=" ")
    run(c)

    prog = [Assign("x", Number(0)),
            While(BinOp("<", Variable("x"), Number(5)), [
                If(BinOp("==", Variable("x"), Number(1)), [Print(Variable("x"))], []),
                Assign("x", BinOp("+", Variable("x"), Number(1))),
                If(BinOp("==", Variable("x"), Number(3)), [Print(Variable("x"))], []),
            ])]

    before = Compiler()
    for st in prog:
        before.compile_stmt(st)
    before.emit("HALT")
    print("\nДо оптимизации:")
    print(disasm(before))
    n1 = run(before, stats=True)

    after = Compiler()
    for st in prog:
        after.compile_stmt(st)
    after.emit("HALT")
    after.optimize()                          
    print("\nПосле оптимизации (вариант 16):")
    print(disasm(after))
    n2 = run(after, stats=True)
    print(f"\nВыполнено инструкций: до {n1}, после {n2}")