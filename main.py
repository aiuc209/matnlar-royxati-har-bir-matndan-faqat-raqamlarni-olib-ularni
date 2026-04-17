def extract_numbers(texts):
    result = []
    for text in texts:
        numbers = ''.join(filter(str.isdigit, text))
        result.append(int(numbers) if numbers else 0)
    return result

texts = ["abc123", "def456", "ghi", "jkl789"]
print(extract_numbers(texts))
