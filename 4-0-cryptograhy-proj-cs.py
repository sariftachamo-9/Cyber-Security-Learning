#BASIC Cryptography
#basic encryption using encrypt() of the plain text and decrypt(encrypted text) in it

from cryptography.fernet import Fernet

#fernet for key and used that key for cipher text
key = Fernet.generate_key() 
print("Key is:",key)

cipher = Fernet(key)
# print("Cipher text is:", cipher)

#using this lets make a message encrypted and the again decrypted
# message ="Hello World".encode()


#what if the user are asked to input the data
message = input("Enter the message which you what to encrypt and decrypt:")
print("Orginal Message:",message)




#.encode()=>convets byte into bits
encryped_msg = cipher.encrypt(message.encode())
print("Encrypted Message is:",encryped_msg)

decrpted_msg = cipher.decrypt(encryped_msg)
print("Decrypted Message is:",decrpted_msg)

print("\n")
