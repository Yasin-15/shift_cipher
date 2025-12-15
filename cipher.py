def encrypt(text, shift):
    """
    Encrypts the text using a shift cipher.
    
    Args:
        text (str): The input text to encrypt.
        shift (int): The number of positions to shift.
        
    Returns:
        str: The encrypted text.
    """
    result = ""
    
    # traverse text
    for i in range(len(text)):
        char = text[i]
        
        # Encrypt uppercase characters
        if (char.isupper()):
            # ord('A') is 65. We subtract, add shift, modulo 26, then add back.
            result += chr((ord(char) + shift - 65) % 26 + 65)
            
        # Encrypt lowercase characters
        elif (char.islower()):
            # ord('a') is 97
            result += chr((ord(char) + shift - 97) % 26 + 97)
            
        else:
            # Leave non-alphabetic characters alone
            result += char
            
    return result

def decrypt(text, shift):
    """
    Decrypts the text using a shift cipher.
    
    Args:
        text (str): The input text to decrypt.
        shift (int): The number of positions to shift back.
        
    Returns:
        str: The decrypted text.
    """
    # Decryption is just encryption with negative shift
    return encrypt(text, -shift)
