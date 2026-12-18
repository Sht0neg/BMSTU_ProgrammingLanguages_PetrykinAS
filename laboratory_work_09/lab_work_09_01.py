import re


def search_data(text: str):
    return re.findall(r"\b\d{2}\.\d{2}\.(?:\d{4}|\d{2})\b", text)


def search_time(text: str):
    return re.findall(r"(?<!\d[.:])\b(?:[01]\d|2[0-3])[.:][0-5]\d\b(?![.:]\d)", text)


def search_int(text: str):
    return re.findall(r"[-+]?\d+", text)


def search_float(text: str):
    return re.findall(r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)", text)


def search_natural(text: str):
    return re.findall(r"\d+", text)


def search_caps(text: str):
    return re.findall(r"[А-ЯЁA-Z]{2,}", text)


def search_rus_then_digit(text: str):
    return re.findall(r"\b\w*[а-яА-ЯёЁ]\w*\d\w*\b", text)


def search_capital_start(text: str):
    return re.findall(r"\b[А-ЯЁA-Z]\w*", text)


def search_vowel_start(text: str):
    return re.findall(r"\b[аеёиоуыэюяАЕЁИОУЫЭЮЯaeiouAEIOU]\w*", text)


if __name__ == "__main__":
    s_dt = "23.11.2025 hfjhsjkhjd 23.12.25 fdsjkljkdf 12.33, kflksdlf 22.10. 22:33:"
    s_int = "7 +17 -42 0013"
    s_float = "3.14 -0.5 +.25 7. .5 10"
    s_nat = "x45y aaa123bbb 7"
    s_words = ("ааа БББ ввв папаВВВввв СОБАКА Жучок5 б1a2 1б "
               "Москва Python айва Ёлка улица Orange Эхо Юра Яблоко")

    print("Даты:        ", *search_data(s_dt))
    print("Время:       ", *search_time(s_dt))
    print("Целые:       ", *search_int(s_int))
    print("Вещественные:", *search_float(s_float))
    print("Натуральные: ", *search_natural(s_nat))
    print("КАПС:        ", *search_caps(s_words))
    print("Рус+цифра:   ", *search_rus_then_digit(s_words))
    print("С заглавной: ", *search_capital_start(s_words))
    print("С гласной:   ", *search_vowel_start(s_words))

