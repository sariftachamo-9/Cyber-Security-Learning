import re
def password_strength_checker(password):
    strength = 0
    feedback = []

    if len(password) >= 8:
        strength += 1
    else:
        feedback.append("at leasr 8 characters ") #r stands for raw string as regix
    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        feedback.append("at least one uppercase ")
    if re.search(r"[a-z]", password):
        strength += 1
    else:
        feedback.append("at least one lowe case ")
    if re.search(r"[!@#$%^]", password):
        strength += 1
    else:
        feedback.append("at least one special character ")
    if re.search(r"\d", password):
        strength += 1
    else:
        feedback.append("at least one number ")
    if strength == 5:
        return("Strong Password")
    else:
        return "Weak Password "+"".join(feedback)
password = input("Enter your password : ")   
result = password_strength_checker(password)
print(result)