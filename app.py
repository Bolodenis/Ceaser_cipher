import string
"A Caesar cipher is a simple encryption technique that shifts letters in the alphabet by a fixed number."

"This program encrypts and decrypts text using a Caesar cipher."

"The cipher() function is the core of the program."
"It takes three parameters: text, shift, and encrypt."
"text is the message to be encrypted or decrypted."
"shift is the number of positions to move each letter."
"encrypt determines whether to encrypt (True) or decrypt (False)."

def cipher(text, shift, encrypt=True):
    "a function to test the program"
    if shift < 1 or shift > 25:
        return "number must not be less than 1 or more than 25"

    if not encrypt:
        shift = -shift

    lower = string.ascii_lowercase
    upper = string.ascii_uppercase

    shifted = (
        lower[shift:] + lower[:shift] +
        upper[shift:] + upper[:shift]
    )

    table = str.maketrans(lower + upper, shifted)
    return text.translate(table)


def encrypt(text, shift):
    return cipher(text, shift)

def decrypt(text, shift):
    return cipher(text, shift, encrypt =False)

encrypted_text = cipher("Hello, I love python", 5)
print(encrypted_text)

decrypted_text = decrypt("Mjqqt, N qtaj udymts", 5)
print(decrypted_text)