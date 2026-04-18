def encrypt(text, shift):
    result = ""

    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            encrypted_char = chr((ord(ch) - base + shift) % 26 + base)
            result += encrypted_char
        else:
            result += ch  # keep spaces/symbols same

    return result


def decrypt(text, shift):
    return encrypt(text, 26 - shift)


def brute_force(text):
    print("\nBrute Force Results:")
    for i in range(1, 26):
        print(f"Shift {i}: {decrypt(text, i)}")


def main():
    print("=== Caesar Cipher ===")
    print("1. Encrypt")
    print("2. Decrypt")
    print("3. Brute Force Attack")

    choice = input("Enter choice: ")

    if choice in ['1', '2', '3']:
        text = input("Enter text: ")
        shift = int(input("Enter shift value: "))

        if choice == '1':
            encrypted = encrypt(text, shift)
            print("Encrypted:", encrypted)

        elif choice == '2':
            decrypted = decrypt(text, shift)
            print("Decrypted:", decrypted)

        elif choice == '3':
            brute_force(text)

    else:
        print("Invalid choice!")


if __name__ == "__main__":
    main()