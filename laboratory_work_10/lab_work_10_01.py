import sys
from pathlib import Path
from lexer import lexer, LexError

SEPARATOR = "—"


def main():
    source_path = Path("programm.bmstu")

    try:
        source = source_path.read_text(encoding="utf-8")
        print(source_path)
        print(source)

        tokens = lexer(source).get_tokens()

        header = f"{'№':>4}  {'Тип':<8}  {'Значение':<30}  {'Строка':>6}  {'Столбец':>7}"
        print(header)
        print(SEPARATOR * len(header))

        for i, t in enumerate(tokens, 1):
            print(f"{i:>4}  {t.type:<8}  {t.value:<30}  {t.line:>6}  {t.col:>7}")

    except (OSError, LexError) as error:
        print(error, file=sys.stderr)


if __name__ == "__main__":
    main()
