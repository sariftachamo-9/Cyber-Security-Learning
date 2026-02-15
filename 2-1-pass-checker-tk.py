import tkinter as tk
import re

# PASSWORD CHECK FUNCTION 
def check_password(event=None):
    password = pass_entry.get()
    strength = 0
    feedback = []
    total_strength = 6

    output = ""

    # Length check
    if len(password) < 8:
        output += " Password too short (min 8 characters)\n"
    else:
        strength += 1
        output += " Length OK\n"

    # Uppercase
    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        feedback.append("Add at least one uppercase letter")

    # Lowercase
    if re.search(r"[a-z]", password):
        strength += 1
    else:
        feedback.append("Add at least one lowercase letter")

    # Digit
    if re.search(r"\d", password):
        strength += 1
    else:
        feedback.append("Add at least one number")

    # Special character
    if re.search(r"[!@#$%^&*()_+=\-]", password):
        strength += 1
    else:
        feedback.append("Add a special character (!@#$ etc.)")



    # Strength score
    score = strength / total_strength
    output += f"\nStrength: {strength}/{total_strength}\n"

    # Final result
    if score < 0.4:
        level = "WEAK "
        color = "red"
    elif score < 0.7:
        level = "MODERATE "
        color = "orange"
    else:
        level = "STRONG "
        color = "green"

    output += f"Status: {level}\n"

    # Feedback
    if feedback:
        output += "\nSuggestions:\n"
        output += "\n".join(f"- {f}" for f in feedback)

    result_label.config(text=output, fg=color)

#\UI SETUP\
root = tk.Tk()
root.title("Live Password Strength Checker")
root.geometry("500x420")
root.resizable(False, False)

title = tk.Label(root, text="🔐 Live Password Strength Checker",
                 font=("Arial", 18, "bold"))
title.pack(pady=15)

pass_label = tk.Label(root, text="Enter Password:", font=("Arial", 13))
pass_label.pack()

pass_entry = tk.Entry(root, font=("Arial", 14), show="*")
pass_entry.pack(pady=8)

# 🔑 KEY RELEASE BINDING (LIVE CHECK)
pass_entry.bind("<KeyRelease>", check_password)

result_label = tk.Label(root, text="", font=("Arial", 11), justify="left")
result_label.pack(pady=15)

root.mainloop()
