import tkinter as tk
from tkinter import messagebox
import hashlib
import os

class LoginApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Login App")
        self.root.geometry("400x300")
        self.root.configure(bg="#A9A9A9")

        self.create_widgets()
        self.users = self.load_users()

    def create_widgets(self):
        # Welcome label
        welcome_label = tk.Label(self.root, text="Hello in the BMI app", bg="#A9A9A9", fg="#292C34", font=("Helvetica", 20, "bold italic"))
        welcome_label.pack()

        # Login frame
        self.login_frame = tk.Frame(self.root, bg="#292C34")
        self.login_frame.pack(pady=20)

        # User ID label and entry
        self.create_label_and_entry("User Name:", self.login_frame, 0)

        # Password label and entry
        self.create_label_and_entry("Password:", self.login_frame, 1, show="*")

        # Login button
        self.login_button = tk.Button(self.login_frame, text="LOGIN", command=self.login, width=10)
        self.login_button.grid(row=2, column=0, columnspan=2, pady=15)

        # New user link
        new_user_label = tk.Label(self.login_frame, text="Don't have an account?", fg="white", bg="#292C34")
        new_user_label.grid(row=3, column=0, pady=5)

        # Register button
        self.register_button = tk.Button(self.login_frame, text="Register", command=self.register, relief="groove", border="4", highlightbackground="cyan2", highlightcolor="cyan2", highlightthickness=5, bg="white", overrelief="raised", bd=2, padx=5, pady=5)
        self.register_button.grid(row=4, column=0, columnspan=2, pady=10)

    def create_label_and_entry(self, label_text, frame, row, show=None):
        label = tk.Label(frame, text=label_text, fg="white", bg="#292C34")
        label.grid(row=row, column=0, padx=10, pady=10)
        entry = tk.Entry(frame, width=20, show=show)
        entry.grid(row=row, column=1, padx=10, pady=10)

        # تخزين مرجع لحقل الإدخال
        if label_text == "User Name:":
            self.userid_entry = entry
        elif label_text == "Password:":
            self.password_entry = entry

    def load_users(self):
        if os.path.exists("users.txt"):
            with open("users.txt", "r") as f:
                users = {}
                for line in f.readlines():
                    username, password = line.strip().split(":")
                    users[username] = password
                return users
        return {}

    def save_users(self):
        with open("users.txt", "w") as f:
            for username, password in self.users.items():
                f.write(f"{username}:{password}\n")

    def login(self):
        username = self.userid_entry.get()
        password = self.password_entry.get()

        if username in self.users:
            hashed_password = hashlib.sha256(password.encode()).hexdigest()
            if hashed_password == self.users[username]:
                messagebox.showinfo("Login Success", f"Welcome, {username}! BMI wishes you to be better!")
                if hasattr(self, 'on_login_success'):
                    self.on_login_success(username)  # استدعاء الدالة عند نجاح تسجيل الدخول
            else:
                messagebox.showerror("Login Failed", "Invalid password")
        else:
            messagebox.showerror("Login Failed", "Invalid username")

    def register(self):
        register_window = tk.Toplevel(self.root)
        register_window.title("Register")

        # إنشاء حقول التسجيل
        self.create_registration_fields(register_window)

    def create_registration_fields(self, window):
        username_label = tk.Label(window, text="Username:")
        username_label.pack()
        username_entry = tk.Entry(window)
        username_entry.pack()

        password_label = tk.Label(window, text="Password:")
        password_label.pack()
        password_entry = tk.Entry(window, show="*")
        password_entry.pack()

        confirm_password_label = tk.Label(window, text="Confirm Password:")
        confirm_password_label.pack()
        confirm_password_entry = tk.Entry(window, show="*")
        confirm_password_entry.pack()

        register_button = tk.Button(window, text="Register", command=lambda: self.register_user(username_entry, password_entry, confirm_password_entry))
        register_button.pack()

    def register_user(self, username_entry, password_entry, confirm_password_entry):
        username = username_entry.get()
        password = password_entry.get()
        confirm_password = confirm_password_entry.get()

        # التحقق من تطابق كلمات السر
        if password != confirm_password:
            messagebox.showerror("Registration Failed", "Passwords do not match!")
            return

        # التحقق إذا كان اسم المستخدم موجود بالفعل
        if username in self.users:
            messagebox.showerror("Registration Failed", "Username already exists!")
            return

        # إذا كانت جميع المدخلات صحيحة، نقوم بتشفير كلمة السر ثم حفظ المستخدم
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        self.users[username] = hashed_password
        self.save_users()
        messagebox.showinfo("Registration Success", f"User {username} has been registered successfully!")
        username_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)
        confirm_password_entry.delete(0, tk.END)

# بداية التطبيق
if __name__ == "__main__":
    root = tk.Tk()
    app = LoginApp(root)
    root.mainloop()