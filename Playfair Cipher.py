print("===== PLAYFAIR CIPHER =====")

# Create 5x5 Matrix
def create_matrix(key):
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    key = key.upper().replace("J", "I")
    result = ""

    for ch in key + alphabet:
        if ch in alphabet and ch not in result:
            result += ch

    return [list(result[i:i+5]) for i in range(0, 25, 5)]


# Find Position
def find_position(matrix, ch):
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == ch:
                return r, c


# Prepare Text
def prepare_text(text):
    text = "".join(c for c in text.upper().replace("J", "I") if c.isalpha())
    pairs = []
    i = 0

    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else "X"

        if a == b:
            b = "X"
            i += 1
        else:
            i += 2

        pairs.append((a, b))

    return pairs


# Encryption and Decryption
def playfair(text, matrix, mode):
    pairs = prepare_text(text) if mode == "encrypt" else [
        (text[i], text[i+1]) for i in range(0, len(text), 2)
    ]

    result = ""
    shift = 1 if mode == "encrypt" else -1

    for a, b in pairs:
        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        if r1 == r2:
            result += matrix[r1][(c1+shift) % 5] + matrix[r2][(c2+shift) % 5]

        elif c1 == c2:
            result += matrix[(r1+shift) % 5][c1] + matrix[(r2+shift) % 5][c2]

        else:
            result += matrix[r1][c2] + matrix[r2][c1]

    return result


# Main Program
key = input("Enter Keyword: ")
text = input("Enter Plain Text: ")

matrix = create_matrix(key)

print("\nKey Matrix:")
for row in matrix:
    print(row)

encrypted = playfair(text, matrix, "encrypt")
print("\nEncrypted Text:", encrypted)

decrypted = playfair(encrypted, matrix, "decrypt")
print("Decrypted Text:", decrypted)