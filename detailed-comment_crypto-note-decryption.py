# ##lets make for decryption

# from Crypto.Cipher import AES
# from Crypto.Random import get_random_bytes
# from hashlib import sha256 #secure hasing algo using 256 bits irreversible digest
# import base64 # convrting into binary data for transmissionor storage


# #decrypt garna lai first encrypted text chayo
# ## unpadding chayo

# def unpadding(text):
#     padding_text = ord(text[-1])
#     return text[:-padding_text]

# def decrypt_aes(encrypted_text,key):
#     #starts a block that might generate error
#     try:
#         encrypted_data = base64.b64decode(encrypted_text.strip())
#         iv = encrypted_data[:16]#extract iv
#         encrypted_msg = encrypted_data[16:] #extract encrypted text

#         cipher = AES.new(key, AES.MODE_CBC,iv)
#         decrypted_text = cipher.decrypt(encrypted_msg).decode('utf-8')

#         return unpadding(decrypted_text)
    
#     # except Exception as e:
#         print("Decryption Error:",e)
#         return None
    
# if __name__ == "__main__":
#     password = "mysecurepassword"
#     key = sha256(password.encode()).digest()

#     user_input= input("Enter the encrypted text:")
#     decrypted = decrypt_aes(user_input,key)
#     print("Decrypt data is :", decrypted)

from Crypto.Cipher import AES
from hashlib import sha256  # Secure hashing algorithm, 256-bit digest
import base64  # For converting binary data into a safe text format

# Function to remove PKCS7 padding
def unpadding(text):
    pad_len = ord(text[-1])  # Get the last character to find padding length
    return text[:-pad_len]   # Remove the padding

# Function to decrypt AES-encrypted text
def decrypt_aes(encrypted_text, key):
    try:
        # Decode the Base64 string to get raw bytes
        encrypted_data = base64.b64decode(encrypted_text.strip())
        
        # Extract the first 16 bytes as IV and the rest as the ciphertext
        iv = encrypted_data[:16]
        encrypted_message = encrypted_data[16:]

        # Initialize AES cipher for decryption
        cipher = AES.new(key, AES.MODE_CBC, iv)
        
        # Decrypt the ciphertext and decode bytes to string
        decrypted_bytes = cipher.decrypt(encrypted_message)
        decrypted_text = decrypted_bytes.decode('utf-8')

        # Remove padding to get original plaintext
        return unpadding(decrypted_text)
    
    except Exception as e:
        print("Decryption error:", e)
        return None

# Example usage
if __name__ == "__main__":
    # Use the same password to generate the AES key
    password = "mysecurepassword"
    key = sha256(password.encode()).digest()  # 32-byte AES key

    # Input the encrypted message (produced from your encryption code)
    user_input = input("Enter the encrypted text: ")
    decrypted = decrypt_aes(user_input, key)

    if decrypted is not None:
        print("Decrypted data is:", decrypted)
    else:
        print("Failed to decrypt. Check the input or key.")
