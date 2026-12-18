import re

def search_data(text: str): 
    return re.findall(r"\d{2}\.\d{2}\.(?:\d{4}|\d{2}\b)", text)

def search_time(text: str):
    return re.findall(r"(?<!\d[.:])\b[0-1][0-9][.:][0-5][0-9]\b(?!\d[.:])|(?<![.:]\d)\b2[0-3][.:][0-5][0-9]\b(?![.:]\d)", text)

string = "23.11.2025 hfjhsjkhjd 23.12.25 fdsjkljkdf 12.33, kflksdlf 22.10. 22:33:"

print(*search_time(string))