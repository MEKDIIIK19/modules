def amount(text):
    try:
        value = int(text)
    except ValueError:
        return None
    return value if value > 0 else None


for text in ["abc", "0", "-5", "250"]:
    print(amount(text))