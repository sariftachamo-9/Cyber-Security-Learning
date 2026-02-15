
# # # import re
# # # password = input("Enter the Strong Password:")
# # # strength =0
# # # feedback=[]
# # # # if re.search("(.)\\1{2,}",password):
# # # #     #(.)->any single char and \1{2,}->auta vanda badi xa ki check garxa
# # # #     feedback.append("You have repeatation of data like 'aaa' and '111':\n Please do correct")
# # # #     pattern_flag =True

# # # # if re.search("[!@#$%^&*()_+-=]",password):
# # # #     strength+=1
# # # #     print("Strength=>",strength)
# # # # else:
# # # #     feedback.append("Use at least one special character:")


# # # if "" in password:
# # #     strength+=1
# # #     print("Strength=>",strength)
# # # else:
# # #     feedback.append("Use at least one space too:")

# # # if re.search("[a-z]",password):
# # #     strength+=1
# # #     print("Strength=>",strength)
# # # else:
# # #     feedback.append("Use at least one lower character:")


# # # if feedback:
# # #      print("\n*****Weak Password*****\n Sugestions")
# # #      for f in feedback:
# # #          print("=>",f)
# # # else:
# # #     print("Congrulation, You made your password preety strong,huh")



# # import tkinter as tk
# # import re

# # def click_button():
# #     password = pass_entry.get()
# #     strength = 0
# #     feedback = []
# #     length = len(password)
# #     total_strength = 7

# #     # Result text holder
# #     result_text = ""

# #     # Password length check
# #     if length < 8:
# #         result_text += "Less Secure Password.\n"
# #     elif length == 8:
# #         result_text += "Lowly Secure but not enough.\n"
# #         strength += 1
# #     elif 8 < length < 12:
# #         result_text += "Mild password and slightly secure.\n"
# #         strength += 1
# #     elif 12 <= length <= 16:
# #         result_text += "Strong and secure.\n"
# #         strength += 1
# #     else:
# #         result_text += "Super Secure.\n"
# #         strength += 1

# #     # Basic pattern checks
# #     if re.search("[A-Z]", password):
# #         strength += 1
# #     else:
# #         feedback.append("Use at least one uppercase letter.")

# #     if re.search("[a-z]", password):
# #         strength += 1
# #     else:
# #         feedback.append("Use at least one lowercase letter.")

# #     if re.search("\\d", password):
# #         strength += 1
# #     else:
# #         feedback.append("Use at least one number.")

# #     if re.search("[!@#~$%^&*()]", password):
# #         strength += 1
# #     else:
# #         feedback.append("Use at least one special character (!,@,# etc.).")

# #     # Check for space usage (complexity)
# #     if " " in password:
# #         strength += 1
# #     else:
# #         feedback.append("Use space for adding complexity (optional).")

# #     # Check for repetition
# #     if not re.search(r"(.)\1{2,}", password):
# #         strength += 1
# #     else:
# #         feedback.append("Avoid repetition like 'aaa' or '111'.")

# #     # Calculate strength score
# #     strength_score = strength / total_strength

# #     if feedback:
# #         result_text += "\nWeak Password. Suggestions:\n" + "\n".join(f"- {f}" for f in feedback)
# #         color = "red"
# #     else:
# #         result_text += "\nCongratulations, your password is strong!"
# #         color = "green"

# #     # Add final score message
# #     if strength_score < 0.6:
# #         result_text += f"\n\nPassword Strength: Weak ({strength_score:.2f})"
# #     elif strength_score <= 0.8:
# #         result_text += f"\n\nPassword Strength: Good ({strength_score:.2f})"
# #     else:
# #         result_text += f"\n\nPassword Strength: Strong ({strength_score:.2f})"

# #     # Show all results in GUI
# #     label1.config(text=result_text, fg=color, justify="left")

# # # GUI setup
# # root = tk.Tk()
# # root.title("Advanced Password Checker")
# # root.geometry("600x400")

# # display = tk.Label(root, text="Advanced Password Checker", font=("arial", 20), bg="light blue")
# # display.grid(row=0, column=0, columnspan=2, pady=10)

# # pass_name = tk.Label(root, text="Password", font=("arial", 15))
# # pass_name.grid(row=1, column=0)

# # pass_entry = tk.Entry(root, font=("arial", 15), show="*")
# # pass_entry.grid(row=1, column=1)

# # button = tk.Button(root, text="Check Password", font=("arial", 12), command=click_button)
# # button.grid(row=2, column=0, columnspan=2, pady=10)

# # label1 = tk.Label(root, text="", font=("arial", 12), wraplength=500, justify="left")
# # label1.grid(row=3, column=0, columnspan=2, pady=10)

# # root.mainloop()







# import tkinter as tk
# import re
# import json
# import os

# def check_password_strength(password):
#     strength = 0
#     feedback = []
#     total_strength = 7
#     length = len(password)

#     # length checks
#     if length < 8:
#         msg = "Less Secure Password."
#     elif length == 8:
#         msg = "Lowly Secure but not enough."
#         strength += 1
#     elif 8 < length < 12:
#         msg = "Mild password and slightly secure."
#         strength += 1
#     elif 12 <= length <= 16:
#         msg = "Strong and secure."
#         strength += 1
#     else:
#         msg = "Super Secure."
#         strength += 1

#     # pattern checks
#     if re.search("[A-Z]", password):
#         strength += 1
#     else:
#         feedback.append("Use at least one uppercase letter.")
#     if re.search("[a-z]", password):
#         strength += 1
#     else:
#         feedback.append("Use at least one lowercase letter.")
#     if re.search("\\d", password):
#         strength += 1
#     else:
#         feedback.append("Use at least one number.")
#     if re.search("[!@#~$%^&*()]", password):
#         strength += 1
#     else:
#         feedback.append("Use at least one special character (!,@,# etc.).")
#     if " " in password:
#         strength += 1
#     else:
#         feedback.append("Use space for complexity (optional).")
#     if not re.search(r"(.)\1{2,}", password):
#         strength += 1
#     else:
#         feedback.append("Avoid repetition like 'aaa' or '111'.")

#     # score calculation
#     score = strength / total_strength

#     # final message
#     if feedback:
#         text = f"{msg}\nWeak Password.\nSuggestions:\n" + "\n".join(f"- {f}" for f in feedback)
#         color = "red"
#     else:
#         text = f"{msg}\nCongratulations, your password looks strong!"
#         color = "green"

#     # append strength score
#     if score < 0.6:
#         text += f"\n\nPassword Strength: Weak ({score:.2f})"
#     elif score <= 0.8:
#         text += f"\n\nPassword Strength: Good ({score:.2f})"
#     else:
#         text += f"\n\nPassword Strength: Strong ({score:.2f})"

#     return text, color, score


# def on_password_change(event=None):
#     password = pass_entry.get()
#     if password.strip() == "": #feedback snga connect grana
#         label_feedback.config(text="", fg="black")
#         return
#     text, color, _ = check_password_strength(password)
#     label_feedback.config(text=text, fg=color)


# def save_to_json():
#     username = user_entry.get().strip()
#     password = pass_entry.get().strip()
#     if not username or not password:
#         label_feedback.config(text="Please fill both username and password.", fg="red")
#         return

#     # check password again before saving
#     _, _, score = check_password_strength(password) #3 wota condition use garya vayera _,_, then score
#     if score < 0.6:
#         label_feedback.config(text="Password too weak. Please strengthen it before signing in.", fg="red")
#         return

#     # create or load JSON file
#     data = {} #{}=> data vitra save hunu pryo
#     filename = "users.json"
#     if os.path.exists(filename):
#         with open(filename, "r") as file:
#             try:
#                 data = json.load(file)
#             except json.JSONDecodeError:
#                 data = {}

#     data[username] = password

#     # save data back
#     with open(filename, "w") as file:
#         json.dump(data, file, indent=4)

#     label_feedback.config(text=f"Account saved successfully!\nUsername: {username}", fg="green")
#     user_entry.delete(0, tk.END)
#     pass_entry.delete(0, tk.END)


# # GUI setup
# root = tk.Tk()
# root.title("Live Password Checker & Sign-In")
# root.geometry("650x500")

# title = tk.Label(root, text="Sign-In Form with Password Strength", font=("arial", 20), bg="lightblue")
# title.grid(row=0, column=0, columnspan=2, pady=15)

# # username
# tk.Label(root, text="Username:", font=("arial", 15)).grid(row=1, column=0, pady=5)
# user_entry = tk.Entry(root, font=("arial", 15))
# user_entry.grid(row=1, column=1, pady=5)

# # password
# tk.Label(root, text="Password:", font=("arial", 15)).grid(row=2, column=0, pady=5)
# pass_entry = tk.Entry(root, font=("arial", 15), show="*")
# pass_entry.grid(row=2, column=1, pady=5)

# # live feedback when typing password
# pass_entry.bind("<KeyRelease>", on_password_change)

# # feedback label
# label_feedback = tk.Label(root, text="", font=("arial", 12), wraplength=550, justify="left")
# label_feedback.grid(row=3, column=0, columnspan=2, pady=10)

# # sign in button
# sign_button = tk.Button(root, text="Sign In", font=("arial", 14), bg="lightgreen", command=save_to_json)
# sign_button.grid(row=4, column=0, columnspan=2, pady=15)

# root.mainloop()


