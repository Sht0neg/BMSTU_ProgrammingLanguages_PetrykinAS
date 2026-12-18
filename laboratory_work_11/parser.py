from lexer import lexer
from ast_nodes import (Программа, Объявл, Присв, Если, Пока, Печать, Возврат,
                       Блок, БинОп, УнОп, Число, Строка, Имя)

TYPES = {"целое", "цел", "вещ", "вещественное", "строка"}


def tokenize(src):                      
    return lexer(src).get_tokens()


class ParseError(Exception):
    def __init__(self, msg, tok):
        super().__init__(msg)
        self.msg = msg
        self.tok = tok

    def where(self):
        return f"[{self.tok.line}:{self.tok.col}]"

    def __str__(self):
        return f"ParseError{self.where()}: {self.msg}"


class Parser:
    def __init__(self, toks):
        self.toks = toks
        self.pos = 0

    def peek(self, k=0):
        i = self.pos + k
        if i < len(self.toks):
            return self.toks[i]
        return self.toks[-1]

    def next(self):
        t = self.peek()
        if t.type != "EOF":
            self.pos += 1
        return t

    def match(self, kind, value=None):  
        t = self.peek()
        if t.type == kind and (value is None or t.value == value):
            self.pos += 1
            return t
        return None

    def expect(self, kind, value=None):  
        t = self.match(kind, value)
        if t is None:
            want = value if value is not None else kind
            raise ParseError(f"ожидалось {want}, получено {self.peek().value!r}", self.peek())
        return t

    def is_op(self, *vals):             
        t = self.peek()
        return t.type == "OP" and t.value in vals
    
    def parse_program(self):
        self.expect("KW", "программа")  
        name = self.expect("ID")
        self.expect("OP", "{")
        body = self.parse_statements()
        self.expect("OP", "}")
        t = self.peek()
        if t.value != "конец":          
            raise ParseError("ожидалось 'конец'", t)
        self.pos += 1
        return Программа(name=name.value, body=body)

    def parse_statements(self):
        out = []
        while True:
            t = self.peek()
            if t.type == "EOF":
                break
            if self.is_op("}"):
                break                   
            out.append(self.parse_statement())
        return out

    def parse_statement(self):
        t = self.peek()
        if t.type == "KW" and t.value == "если":
            return self.parse_if()
        if t.type == "KW" and t.value == "пока":
            return self.parse_while()
        if t.type == "KW" and t.value == "возврат":
            return self.parse_return()
        if self.is_op("{"):
            return self.parse_block()
        if t.type == "ID":
            if t.value == "печать":     
                return self.parse_print()
            nxt = self.peek(1)
            if nxt.type == "OP" and nxt.value == ":":
                return self.parse_decl()
            return self.parse_assign()
        raise ParseError(f"неожиданный токен {t.value!r}", t)

    def parse_block(self):
        self.expect("OP", "{")
        body = self.parse_statements()
        self.expect("OP", "}")
        return Блок(body=body)

    def parse_decl(self):
        name = self.expect("ID")
        self.expect("OP", ":")
        t = self.peek()
        if t.value not in TYPES:        
            raise ParseError("ожидался тип", t)
        self.pos += 1
        init = None
        if self.match("OP", "="):
            init = self.parse_expression()
        self.expect("OP", ";")
        return Объявл(name=name.value, typ=t.value, init=init)

    def parse_assign(self):
        name = self.expect("ID")
        t = self.peek()
        if not self.is_op("=", "+=", "-="):
            raise ParseError(f"ожидался оператор присваивания, получено {t.value!r}", t)
        self.pos += 1
        expr = self.parse_expression()
        self.expect("OP", ";")
        return Присв(name=name.value, op=t.value, expr=expr)

    def parse_if(self):
        self.next()                     # "если"
        cond = self.parse_expression()  
        self.expect("OP", "{")
        then = self.parse_statements()
        self.expect("OP", "}")
        els = None
        if self.match("KW", "иначе"):
            self.expect("OP", "{")
            els = self.parse_statements()
            self.expect("OP", "}")
        return Если(cond=cond, then=then, els=els)

    def parse_while(self):
        self.next()                     # "пока"
        cond = self.parse_expression()
        self.expect("OP", "{")
        body = self.parse_statements()
        self.expect("OP", "}")
        return Пока(cond=cond, body=body)

    def parse_print(self):
        self.next()                     # "печать"
        args = []
        if self.is_op("("):
            self.pos += 1
            args.append(self.parse_expression())
            while self.match("OP", ","):
                args.append(self.parse_expression())
            self.expect("OP", ")")
        self.expect("OP", ";")
        return Печать(args=args)

    def parse_return(self):
        self.next()                     # "возврат"
        expr = None
        if not self.is_op(";"):
            expr = self.parse_expression()
        self.expect("OP", ";")
        return Возврат(expr=expr)

    def parse_expression(self):
        return self.parse_or()

    def parse_or(self):
        node = self.parse_and()
        while self.is_op("||"):
            op = self.next().value
            node = БинОп(op=op, l=node, r=self.parse_and())
        return node

    def parse_and(self):
        node = self.parse_cmp()
        while self.is_op("&&"):
            op = self.next().value
            node = БинОп(op=op, l=node, r=self.parse_cmp())
        return node

    def parse_cmp(self):
        node = self.parse_sum()
        while self.is_op("==", "!=", "<", ">", "<=", ">="):
            op = self.next().value
            node = БинОп(op=op, l=node, r=self.parse_sum())
        return node

    def parse_sum(self):
        node = self.parse_term()
        while self.is_op("+", "-"):
            op = self.next().value
            node = БинОп(op=op, l=node, r=self.parse_term())
        return node

    def parse_term(self):
        node = self.parse_unary()
        while self.is_op("*", "/", "%"):
            op = self.next().value
            node = БинОп(op=op, l=node, r=self.parse_unary())
        return node

    def parse_unary(self):
        if self.is_op("!", "-", "+"):
            op = self.next().value
            return УнОп(op=op, operand=self.parse_unary())
        return self.parse_primary()

    def parse_primary(self):
        t = self.peek()
        if t.type in ("INT", "FLOAT"):
            self.pos += 1
            v = t.value
            if v[:2].lower() == "0x":
                return Число(value=int(v, 16))
            if v[:2].lower() == "0b":
                return Число(value=int(v, 2))
            if t.type == "INT":
                return Число(value=int(v))
            return Число(value=float(v))
        if t.type == "STR":
            self.pos += 1
            return Строка(value=t.value)
        if t.type == "ID":
            self.pos += 1
            return Имя(name=t.value)
        if self.is_op("("):
            self.pos += 1
            node = self.parse_expression()
            self.expect("OP", ")")
            return node
        raise ParseError(f"неожиданный токен {t.value!r}", t)