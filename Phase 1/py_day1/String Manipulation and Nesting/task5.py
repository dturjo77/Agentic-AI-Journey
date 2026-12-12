word = "Hello World"

vowels = 0
for ch in word.lower():
    if ch in "aeiou":
        vowels += 1
print("Vowels:", vowels)

# ord() and chr(): characters <-> numbers
print(ord("A"), chr(66))         # 65 B

# Caesar cipher (shift by 3)
def caesar(text, shift):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            result += chr((ord(ch) - base + shift) % 26 + base)
        else:
            result += ch          # keep spaces/punctuation
    return result

secret = caesar("Hello, World!", 3)
print(secret)                     # Khoor, Zruog!
print(caesar(secret, -3))         # back to original