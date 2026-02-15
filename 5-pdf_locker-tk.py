from tkinter import filedialog, messagebox
import tkinter as tk
import pikepdf
import os

#  Check if PDF Already Locked 

def is_pdf_locked(path):
    try:
        with pikepdf.open(path):
            return False
    except pikepdf.PasswordError:
        return True
    except:
        return True


#  Password Validation Rules 

def validate_password(password):
    rules = []

    if " " in password:
        rules.append("• Avoid spaces")
    if len(password) < 8:
        rules.append("• Minimum 8 characters")
    if not any(c.isupper() for c in password):
        rules.append("• Include at least one uppercase letter")
    if not any(c.islower() for c in password):
        rules.append("• Include at least one lowercase letter")
    if not any(c.isdigit() for c in password):
        rules.append("• Include at least one digit")
    special = "!@#$%^&*()_+[];',./"
    if not any(c in special for c in password):
        rules.append("• Include at least one special character")

    return rules


#  MAIN APP CLASS 

class PDFLocker:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF Locker App")
        self.root.geometry("400x520")

        tk.Label(root, text="PDF Locker App", font=("Arial", 18, "bold")).pack(pady=10)

        # PDF Path
        self.path_var = tk.StringVar()
        tk.Label(root, text="Select PDF File").pack()
        tk.Entry(root, textvariable=self.path_var, width=40).pack(pady=5)
        tk.Button(root, text="Browse", bg="lightblue", command=self.browse).pack()

        self.show_pass1 = False
        self.show_pass2 = False

        # Password Input
        tk.Label(root, text="Enter Password").pack(pady=(15, 0))
        frame1 = tk.Frame(root)
        frame1.pack()

        self.pass1 = tk.Entry(frame1, show="*", width=25)
        self.pass1.pack(side="left")
        self.pass1.bind("<KeyRelease>", self.live_check)

        self.eye1 = tk.Button(frame1, text="👁", command=self.toggle_pass1)
        self.eye1.pack(side="left", padx=5)

        # Feedback Label
        self.feedback_label = tk.Label(root, text="", fg="red")
        self.feedback_label.pack(pady=5)

        # Confirm Password
        tk.Label(root, text="Confirm Password").pack(pady=(15, 0))
        frame2 = tk.Frame(root)
        frame2.pack()

        self.pass2 = tk.Entry(frame2, show="*", width=25)
        self.pass2.pack(side="left")

        self.eye2 = tk.Button(frame2, text="👁", command=self.toggle_pass2)
        self.eye2.pack(side="left", padx=5)

        # Lock Button
        tk.Button(root, text="Lock PDF", bg="green", fg="white",
                  width=15, command=self.lock_pdf).pack(pady=20)

    # Browse File 
    def browse(self):
        file = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
        if file:
            self.path_var.set(file)

    #  Live Password Check 
    def live_check(self, event):
        pwd = self.pass1.get()
        rules = validate_password(pwd)

        if rules:
            self.feedback_label.config(
                text="Weak Password:\n" + "\n".join(rules),
                fg="red"
            )
        else:
            self.feedback_label.config(text="Strong Password ✔", fg="green")

    #  Toggle Password Visibility 
    def toggle_pass1(self):
        self.show_pass1 = not self.show_pass1
        if self.show_pass1:
            self.pass1.config(show="")
            self.eye1.config(text="🙈")
        else:
            self.pass1.config(show="*")
            self.eye1.config(text="👁")

    def toggle_pass2(self):
        self.show_pass2 = not self.show_pass2
        if self.show_pass2:
            self.pass2.config(show="")
            self.eye2.config(text="🙈")
        else:
            self.pass2.config(show="*")
            self.eye2.config(text="👁")

    # Lock PDF Function 
    def lock_pdf(self):
        pdf_path = self.path_var.get()

        if not pdf_path:
            messagebox.showerror("Error", "Please select a PDF first!")
            return

        if is_pdf_locked(pdf_path):
            messagebox.showerror("Error", "PDF is already locked or unreadable.")
            return

        pwd1 = self.pass1.get()
        pwd2 = self.pass2.get()

        rules = validate_password(pwd1)
        if rules:
            messagebox.showerror("Error", "Password does not meet requirements:\n" + "\n".join(rules))
            return

        if pwd1 != pwd2:
            messagebox.showerror("Error", "Passwords do NOT match!")
            return

        try:
            with pikepdf.open(pdf_path) as pdf:
                out = pdf_path.replace(".pdf", "_locked.pdf")
                pdf.save(out, encryption=pikepdf.Encryption(user=pwd1, owner=pwd1))

            messagebox.showinfo("Success", f"PDF locked successfully!\nSaved as:\n{out}")

        except Exception as e:
            messagebox.showerror("Error", str(e))


#Run App
root = tk.Tk()
PDFLocker(root)
root.mainloop()
