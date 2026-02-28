print("Caesar Cipher")

# Encryption function
def caesar_encrypt(text_input, shift_amount):
    result_encrypted = ''  # Holds the encrypted message
    
    for char in text_input:  # Go through each character
        if char in lowercase_letters:
            result_encrypted += lowercase_letters[(lowercase_letters.index(char) + shift_amount) % 26]  #to shift characters forward
        elif char in uppercase_letters:
            result_encrypted += uppercase_letters[(uppercase_letters.index(char) + shift_amount) % 26]
        else:
            result_encrypted += char  # Keep symbols and spaces as is

    return result_encrypted  # Return the final encrypted message


# Decryption function
def caesar_decrypt(cipher_input, shift_amount):
    result_decrypted = ''  # Holds the decrypted message
    
    for char in cipher_input:
        if char in lowercase_letters:
            result_decrypted += lowercase_letters[(lowercase_letters.index(char) - shift_amount) % 26]  #to shift characters backward
        elif char in uppercase_letters:
            result_decrypted += uppercase_letters[(uppercase_letters.index(char) - shift_amount) % 26]
        else:
            result_decrypted += char  # Keep symbols and spaces as is

    return result_decrypted  # Return the final decrypted message


# Alphabet references
lowercase_letters = 'abcdefghijklmnopqrstuvwxyz'
uppercase_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


# Main Program (for User Input)

user_message = input("Type your message here: ")
user_shift = int(input("Type shift number: "))

encrypted_message = caesar_encrypt(user_message, user_shift)
print("Your Encrypted Message:", encrypted_message)

decrypted_message = caesar_decrypt(encrypted_message, user_shift)
print("Your Decrypted Message:", decrypted_message)