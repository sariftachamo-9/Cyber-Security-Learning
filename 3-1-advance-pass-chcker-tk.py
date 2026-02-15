import tkinter as tk
import re

def check_password():
    password = pass_entry.get()
    strength = 0
    feedback = []
    result = ""

    # Length check
    if len(password) >= 8:
        strength += 1
        result += "✔ Length OK\n"
    else:
        feedback.append("Password must be at least 8 characters")

    # Uppercase
    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        feedback.append("Add an uppercase letter")

    # Lowercase
    if re.search(r"[a-z]", password):
        strength += 1
    else:
        feedback.append("Add a lowercase letter")

    # Number
    if re.search(r"\d", password):
        strength += 1
    else:
        feedback.append("Add a number")

    # Special character
    if re.search(r"[!@#$%^&*()]", password):
        strength += 1
    else:
        feedback.append("Add a special character")

    # Repetition check
    if not re.search(r"(.)\1{2,}", password):
        strength += 1
    else:
        feedback.append("Avoid repeated characters (aaa, 111)")

    # Strength score
    score = strength / 6

    if score < 0.4:
        status, color = "Weak ", "red"
    elif score < 0.7:
        status, color = "Moderate ", "orange"
    else:
        status, color = "Strong ", "green"

    result += f"\nPassword Strength: {status} ({score:.2f})\n"

    if feedback:
        result += "\nSuggestions:\n" + "\n".join(f"- {f}" for f in feedback)

    label1.config(text=result, fg=color, justify="left")

# ---------------- UI ----------------
root = tk.Tk()
root.title("Simple Password Checker")
root.geometry("500x350")

title = tk.Label(root, text=" Password Checker", font=("Arial", 18, "bold"))
title.pack(pady=10)

tk.Label(root, text="Enter Password:", font=("Arial", 13)).pack()

pass_entry = tk.Entry(root, font=("Arial", 14), show="*")
pass_entry.pack(pady=5)

tk.Button(root, text="Check Password", command=check_password).pack(pady=10)

label1 = tk.Label(root, text="", font=("Arial", 11), wraplength=450, justify="left")
label1.pack(pady=10)

root.mainloop()
