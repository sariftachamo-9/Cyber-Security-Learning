import tkinter as tk
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from hashlib import sha256
import base64

# ---------------- AES LOGIC ----------------

def pad(text):
    pad_len = 16 - (len(text) % 16)
    return text + chr(pad_len) * pad_len

def unpad(text):
    pad_len = ord(text[-1])
    return text[:-pad_len]

def encrypt_aes(plain_text, key):
    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    encrypted = cipher.encrypt(pad(plain_text).encode())
    return base64.b64encode(iv + encrypted).decode()

def decrypt_aes(encrypted, key):
    try:
        encrypted_text = base64.b64decode(encrypted)
        iv = encrypted_text[:16]
        encrypted_msg = encrypted_text[16:]
        cipher = AES.new(key, AES.MODE_CBC, iv)
        decrypted = cipher.decrypt(encrypted_msg).decode()
        return unpad(decrypted)
    except:
        return None

# ---------------- GUI ACTIONS ----------------

def encrypt_text():
    text = input_box.get("1.0", tk.END).strip()
    if not text:
        output_label.config(text="Enter text to encrypt", fg="red")
        return

    encrypted = encrypt_aes(text, key)
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, encrypted)
    output_label.config(text="Encrypted Successfully", fg="green")

def decrypt_text():
    text = input_box.get("1.0", tk.END).strip()
    if not text:
        output_label.config(text="Enter text to decrypt", fg="red")
        return

    decrypted = decrypt_aes(text, key)
    if decrypted is None:
        output_label.config(text="Invalid encrypted data", fg="red")
    else:
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, decrypted)
        output_label.config(text="Decrypted Successfully", fg="green")

# ---------------- GUI SETUP ----------------

root = tk.Tk()
root.title("AES Encrypt / Decrypt")
root.geometry("600x450")

# Password (fixed like your code)
password = "mysecretpassword"
key = sha256(password.encode()).digest()

tk.Label(root, text="AES Encryption Tool", font=("Arial", 18, "bold")).pack(pady=10)

tk.Label(root, text="Input Text:", font=("Arial", 12)).pack(anchor="w", padx=20)
input_box = tk.Text(root, height=5, font=("Arial", 11))
input_box.pack(fill="x", padx=20, pady=5)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Encrypt", width=15, command=encrypt_text).pack(side="left", padx=10)
tk.Button(btn_frame, text="Decrypt", width=15, command=decrypt_text).pack(side="left", padx=10)

tk.Label(root, text="Output:", font=("Arial", 12)).pack(anchor="w", padx=20)
output_box = tk.Text(root, height=6, font=("Arial", 11))
output_box.pack(fill="x", padx=20, pady=5)

output_label = tk.Label(root, text="", font=("Arial", 11))
output_label.pack(pady=5)

root.mainloop()
