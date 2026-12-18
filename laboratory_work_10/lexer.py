from tokens import Token

KEYWORDS = {"если", "иначе", "пока", "возврат", "функция", "истина", "ложь", "программа"}
SINGLE = set("+-*/%=<>!(){}[],;.:")
DOUBLE = {"==", "!=", "<=", ">=", "+=", "-=", "&&", "||", "++"}


class lexer:
    def __init__(self, text: str):
        self.text = text
        self.cur_symbol = 0
        self.cur_string = 1
        self.cur_column = 1

    def get_symbol(self, offset: int = 0) -> str:
        return self.text[self.cur_symbol + offset] if self.cur_symbol + offset < len(self.text) else ""

    def to_new_symbol(self) -> str:
        symbol = self.get_symbol()
        self.is_new_string(symbol)
        return symbol

    def is_new_string(self, char: str):
        if char == "\n":
            self.cur_string += 1
            self.cur_column = 1
        else:
            self.cur_column += 1
        self.cur_symbol += 1

    def get_tokens(self) -> list[Token]:
        tokens = []
        while self.cur_symbol < len(self.text):
            ch = self.get_symbol()
            if ch.isspace():
                self.to_new_symbol()
            elif ch == "/" and self.get_symbol(1) == "/":
                self.skip_line_comment()
            elif ch == "/" and self.get_symbol(1) == "*":
                self.skip_block_comment()
            elif ch.isdigit() or (ch == "." and self.get_symbol(1).isdigit()):
                tokens.append(self.read_number())
            elif ch.isalpha() or ch == "_":
                tokens.append(self.read_identifier())
            elif ch == '"' or ch == "'":
                tokens.append(self.read_string())
            elif ch in SINGLE:
                tokens.append(self.read_operator())
            else:
                raise LexError(f"недопустимый символ {ch!r}", self.cur_string, self.cur_column)
        tokens.append(Token("EOF", "", self.cur_string, self.cur_column))
        return tokens

    def skip_line_comment(self):
        while self.get_symbol() not in ("", "\n"):
            self.to_new_symbol()

    def skip_block_comment(self):
        depth = 1                       
        i = self.cur_symbol + 2         

        while i < len(self.text) and depth > 0:
            if self.text[i:i + 2] == "/*":
                depth += 1              
                i += 2
            elif self.text[i:i + 2] == "*/":
                depth -= 1              
                i += 2
            else:
                i += 1

        if depth > 0:                  
            raise LexError("незакрытый блочный комментарий",
                        self.cur_string, self.cur_column)

        skipped = self.text[self.cur_symbol:i]
        skipped_strings = skipped.count("\n")
        if skipped_strings:
            self.cur_string += skipped_strings
            self.cur_column = len(skipped) - skipped.rfind("\n")
        else:
            self.cur_column += len(skipped)
        self.cur_symbol = i


    def read_operator(self) -> Token:
        first_symbol = self.to_new_symbol()
        if first_symbol + self.get_symbol() in DOUBLE:
            self.to_new_symbol()
            return Token("OP", first_symbol + self.get_symbol(-1), self.cur_string, self.cur_column - 2)
        return Token("OP", first_symbol, self.cur_string, self.cur_column - 1)

    def read_number(self) -> Token:
        start = self.cur_symbol

        def get_digits(symbols_list: list) -> int:
            first_digit = self.cur_symbol
            while self.get_symbol() in symbols_list:
                self.cur_symbol += 1
            return self.cur_symbol - first_digit

        if self.text[start : start + 2].lower() in ("0x", "0b"):
            prefix = self.text[start : start + 2]
            self.cur_symbol += 2
            if get_digits("0123456789abcdefABCDEF" if prefix.lower() == "0x" else "01") == 0:
                raise LexError(f"ожидаются цифры после {prefix!r}", self.cur_string, self.cur_column)
        else:
            get_digits("0123456789")
            if self.get_symbol() == "." and self.get_symbol(1).isdigit():
                self.cur_symbol += 1
                get_digits("0123456789")
            if self.get_symbol() in "eE":
                self.cur_symbol += 1
                if self.get_symbol() in "+-":
                    self.cur_symbol += 1
                if get_digits("0123456789") == 0:
                    raise LexError("ожидаются цифры в экспоненте", self.cur_string, self.cur_column + (self.cur_symbol - start))

        lexeme = self.text[start : self.cur_symbol]
        self.cur_column += len(lexeme)
        kind = "FLOAT" if any(c in ".eE" for c in lexeme) else "INT"
        return Token(kind, lexeme, self.cur_string, self.cur_column - len(lexeme))


    def read_identifier(self) -> Token:
        line, col, start = self.cur_string, self.cur_column, self.cur_symbol
        while self.get_symbol().isalnum() or self.get_symbol() == "_":
            self.to_new_symbol()
        lexeme = self.text[start:self.cur_symbol]
        kind = "KW" if lexeme in KEYWORDS else "ID"
        return Token(kind, lexeme, line, col)

    def read_string(self) -> Token:
        line, col = self.cur_string, self.cur_column
        quote = self.to_new_symbol()
        parts = []
        escapes = {"n": "\n", "t": "\t", '"': '"', "'": "'", "\\": "\\"}
        while True:
            ch = self.get_symbol()
            if ch == "":
                raise LexError("строка не закрыта до конца файла", line, col)
            if ch == "\n":
                raise LexError("перевод строки внутри литерала", line, col)
            if ch == quote:
                self.to_new_symbol()
                return Token("STR", "".join(parts), line, col)
            if ch == "\\":
                self.to_new_symbol()
                esc = self.get_symbol()
                if esc not in escapes:
                    raise LexError(f"неизвестная escape-последовательность \\{esc}", self.cur_string, self.cur_column)
                parts.append(escapes[esc])
                self.to_new_symbol()
            else:
                parts.append(self.to_new_symbol())


class LexError(Exception):
    def __init__(self, msg, line, col):
        super().__init__(msg)
        self.msg = msg
        self.line = line
        self.col = col

    def where(self):
        return f"[{self.line}:{self.col}]"

    def __str__(self):
        return f"LexError {self.where()}: {self.msg}"
