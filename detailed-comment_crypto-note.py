#kunai cryptography work huna lai first ma padding hunu paryo then decrypt lai unpading hunu 
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from hashlib import sha256
import base64

#cover up all the unfilled space-> need 8 but have only 5 then 3 are arndomly filled
def padding(text):
    padding_length = 16 -  (len(text)%16)
    return text +chr(padding_length) * padding_length
#chr(padding_length)=> convert the padding num into charcter(ASCII Value):'\x07'
# chr(padding_length) * padding_length =>create a string where a padding charcter is repeated
#text+.... => a part of append


def unpadding(text):
    padding_length = ord(text[-1])
#check the last character in padding
    return text[:-padding_length]
#remove the coverup character to regain the orginal text

def encrypt_aes(plain_text,key):
    iv = get_random_bytes(16)
# iv=> used for taking the random value(IV) of 16 bytes=128bits
    cipher = AES.new(key, AES.MODE_CBC,iv)
    #AES.new()=> initialize new cipher
#AES.MODE_CBC => mode of operation  (CBC-> Cipher Blocking Chaining= each block of plain text is XORed using the previous block cipher(before encryption))
#iv= initialization vector

    encrypted_text = cipher.encrypt(padding(plain_text).encode())
#kunai pani data encrypt huna lai plain text + cipher hunu parxa
    return base64.b64encode(iv + encrypted_text).decode()
#base64=> make the binary data safe for transmission or storage  in text based format
#b64encode => function of base64 module that encodes bytes into base64 format
#decode()=> convert base64 byte string into regular string
 

if __name__=="__main__":
    password = "mysecretpassword"
    key = sha256(password.encode()).digest()

    user_input =input("Enter the information for encryption :")

    encrypt_msg = encrypt_aes(user_input,key)
    print("Encrypted PW id:",encrypt_msg)