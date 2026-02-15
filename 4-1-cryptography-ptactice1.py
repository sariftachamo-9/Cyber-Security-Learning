#crypto vaniko just encrypt the plain text and then decrypt the encrypted text in such a way using the key=> extract the orginal text
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from hashlib import sha256
import base64

#now lets do padding which will coverup the unfielded area in the word as it take 8,16,24,.....
def pad(text):
    pad_len = 16 - (len(text) % 16)
    return text + chr(pad_len) * pad_len
     
#cover up all- for making 8,16,24=>Hello(5) rest(3) are coverup


#remove all the cover data using unpadding
def unpad(text):
    pad_len=ord(text[-1])
    return text[:-pad_len]


#aba encryption garam using aes
def encrypt_aes(plain_text,key):
    iv = get_random_bytes(16)  #get random 16 bytes =>128 bits
    cipher = AES.new(key, AES.MODE_CBC, iv) #initialize the cipher using AES

    encrypted = cipher.encrypt(pad(plain_text).encode())

    return base64.b64encode(iv + encrypted).decode('utf-8')

def decrypt_aes(encrypted_text,key):
    try:
        encrypted_data = base64.b64decode(encrypted_text)
        iv = encrypted_data[:16]
        encrypt_msg = encrypted_data[:16]

        cipher = AES.new(key,AES.MODE_CBC,iv)
        decrypted = cipher.decrypt(encrypt_message.decode())

        return base64.b64decode(iv + decrypted).decode('utf-8')
    except Exception:
        return None
 

if __name__ =="__main__":
    password = "mysecurepassword"
    key = sha256(password.encode()).digest()

    plain_text = input("Enter Secret Password For encryption:")

    decrypt_message = decrypt_aes(plain_text,key)
    if  decrypt_message is not None:
        print("Decrypted data is:",decrypt_message)

    else:
        encrypt_message = encrypt_aes(plain_text,key)
        print("Encrypted message will be:",encrypt_message)