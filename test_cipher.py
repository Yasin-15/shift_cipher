from cipher import encrypt, decrypt

def test():
    text = "Hello World!"
    shift = 1
    encrypted = encrypt(text, shift)
    print(f"Original: {text}")
    print(f"Encrypted (shift {shift}): {encrypted}")
    
    decrypted = decrypt(encrypted, shift)
    print(f"Decrypted: {decrypted}")
    
    if text == decrypted:
        print("SUCCESS: Decryption matches original.")
    else:
        print("FAILURE: Decryption does not match original.")

    # Test wrap around
    text2 = "XYZ"
    shift2 = 1
    enc2 = encrypt(text2, shift2)
    print(f"Original: {text2}")
    print(f"Encrypted (shift {shift2}): {enc2}")
    if enc2 == "YZA":
        print("SUCCESS: Wrap around works.")
    else:
        print(f"FAILURE: Expected YZA, got {enc2}")

if __name__ == "__main__":
    test()
