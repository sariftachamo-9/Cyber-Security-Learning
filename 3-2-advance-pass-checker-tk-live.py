import tkinter as tk
import re

def check_password(event=None):
    password = pass_entry.get()
    strength = 0
    feedback = []
    result = ""
    length = len(password)

    # -------- Length check --------
    if length < 8:
        result += " Less Secure Password (too short)\n"
        feedback.append("Password must be at least 8 characters")
    elif length <= 12:
        result += " Mild password length\n"
        strength += 1
    elif length <= 16:
        result += " Strong password length\n"
        strength += 1
    else:
        result += " Very strong password length\n"
        strength += 1

    # -------- Uppercase --------
    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        feedback.append("Add an uppercase letter")

    # -------- Lowercase --------
    if re.search(r"[a-z]", password):
        strength += 1
    else:
        feedback.append("Add a lowercase letter")

    # -------- Number --------
    if re.search(r"\d", password):
        strength += 1
    else:
        feedback.append("Add a number")

    # -------- Special character --------
    if re.search(r"[!@#$%^&*()]", password):
        strength += 1
    else:
        feedback.append("Add a special character")

    # -------- Repetition check --------
    if not re.search(r"(.)\1{2,}", password):
        strength += 1
    else:
        feedback.append("Avoid repeated characters (aaa, 111)")

    # -------- Strength score --------
    total_rules = 6
    score = strength / total_rules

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

# -------- UI --------
root = tk.Tk()
root.title("Live Password Checker")
root.geometry("520x380")

title = tk.Label(root, text=" Live Password Checker",
                 font=("Arial", 18, "bold"))
title.pack(pady=10)

tk.Label(root, text="Enter Password:", font=("Arial", 13)).pack()

pass_entry = tk.Entry(root, font=("Arial", 14), show="*")
pass_entry.pack(pady=5)

#  LIVE CHECK
pass_entry.bind("<KeyRelease>", check_password)

label1 = tk.Label(root, text="", font=("Arial", 11),
                  wraplength=480, justify="left")
label1.pack(pady=10)

root.mainloop()
