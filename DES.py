import pyDes

key = b'12345678'

text = input("Enter Plain Text: ")
message = text.encode()

cipher = pyDes.des(
    key,
    pyDes.ECB,
    pad=None,
    padmode=pyDes.PAD_PKCS5
)

encrypted = cipher.encrypt(message)

print("\n--- DES Encryption ---")
print("Plain Text:", text)
print("Encrypted Text:", encrypted.hex())

decrypted = cipher.decrypt(encrypted)
original = decrypted.decode()

print("\n--- DES Decryption ---")
print("Decrypted Text:", original)