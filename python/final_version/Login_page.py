import customtkinter as ctk
from tkinter import messagebox
from cryptography.fernet import Fernet
import hashlib


class LOGINPAGE(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Login Page")
        self.geometry("400x350")
        ctk.set_appearance_mode("dark")  

        self.label = ctk.CTkLabel(self, text="Login Page", font=("Arial", 24))
        self.label.pack(pady=20)


        self.frame = ctk.CTkScrollableFrame(self)
        self.frame.pack(fill="both", pady=20, padx=20)
        self.username_label = ctk.CTkLabel(self.frame, text="Username:")
        self.username_label.pack(pady=5)
        self.username_entry = ctk.CTkEntry(self.frame)
        self.username_entry.pack(pady=5)

        self.password_label = ctk.CTkLabel(self.frame, text="Password:")
        self.password_label.pack(pady=5)
        self.password_entry = ctk.CTkEntry(self.frame, show="*")
        self.password_entry.pack(pady=5)

        self.login_button = ctk.CTkButton(self.frame, text="Login", command=self.login, hover_color="grey")
        self.login_button.pack(pady=20)

        self.quit_button = ctk.CTkButton(self.frame, text="Quit", command=self.quit, hover_color="grey")
        self.quit_button.pack(pady=5)


        key = Fernet.generate_key()
        self.fernet = Fernet(key)


    
    def hash_password(self, password):
        #hash the password using SHA-256
        m = hashlib.sha256()
        m.update(password.encode())
        
        return m.hexdigest()        

    def encrypt_password(self, password):
        #encrypt the password using Fernet
        
        encrypted_password = self.fernet.encrypt(password.encode())

        return encrypted_password
    

    def decrypt_password(self, encrypted_password):
        #decrypt the password using Fernet
        decrypted_password = self.fernet.decrypt(encrypted_password).decode()

        return decrypted_password

        

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()


        
        hashed_password = self.hash_password(password)
        Hpass = self.hash_password("password")  # Example hashed password 

        if username == "admin" and hashed_password == Hpass:
            messagebox.showinfo("Login Successful", "Welcome to the application!")
           
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")


if __name__ == "__main__":
    app = LOGINPAGE()
    app.mainloop()