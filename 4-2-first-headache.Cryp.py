# from Crypto.Cipher import AES
# from Crypto.Random import get_random_bytes
# from hashlib import sha256
# import base64

# def pad(text):
#     pad_len = 16 - (len(text) % 16)
#     return text + chr(pad_len) *pad_len

# def unpad(text):
#     pad_len = ord(text[-1])
#     return text[:-pad_len]

# def encrypt_aes(plain_text,key):
#     iv =get_random_bytes(16)
#     cipher = AES.new(key, AES.MODE_CBC,iv)

#     encrypt_data = cipher.encrypt(pad(plain_text)).encode()

#     return base64.b64encode(iv+encrypt_data).decode()

# def decrypt_aes(encrypted_data,key):
#     try:
#         encrypted_text = base64.b64decode(encrypted_data)
#         iv = encrypted_text[:16]
#         encrypted_msg = encrypted_text[16:]
#         cipher = AES.new(key,AES.MODE_CBC,iv)
#         decrypt_data = cipher.decrypt(unpad(encrypted_msg)).decode()
#         return decrypt_data

#     except:
#         return None

# if __name__ == "__main__":
#     password ="mysecretpassword" 
#     key = sha256(password.encode()).digest()

#     user_input = input("Enter ewhat to encrypt and what to decrypt:")

#     decryption = decrypt_aes(user_input,key)
#     if decryption is not None:
#         print("Decryption data is:",decryption)
#     else:
#         encryption = encrypt_aes(user_input,key)
#         print("Encryption data is:",encryption)







from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from hashlib import sha256
import base64

def pad(text):
    pad_len = 16 -(len(text) %16)
    return text +chr(pad_len)* pad_len

def unpad(text):
    pad_len = ord(text[-1]) 
    return text[:-pad_len]

def encrypt_eas(plain_text,key):
    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_CBC,iv)
    encrypted = cipher.encrypt(pad(plain_text).encode())
    return base64.b64encode(iv + encrypted).decode()

def decrypt_eas(encrypted,key):
    try:
        encrypt_text = base64.b64decode(encrypted)
        iv = encrypt_text[:16]
        encrypted_msg = encrypt_text[16:]
        cipher = AES.new(key, AES.MODE_CBC,iv)
        decrypted = cipher.decrypt(encrypted_msg).decode("utf-8") 
        return unpad(decrypted)
    except:
        return None

if __name__ == "__main__":
    password ="mysecretpassword"
    key = sha256(password.encode()).digest()

    user_input = input("Enter the data:")

    decryption = decrypt_eas(user_input,key)
    if decryption is not None:
        print("Decryption data is: =",decryption)
    else:
        encryption = encrypt_eas(user_input,key)
        print("Encryption output is: =", encryption)