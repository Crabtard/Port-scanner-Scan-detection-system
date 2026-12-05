from cryptography.fernet import Fernet
import hashlib

hash = hashlib.sha256()

key = Fernet.generate_key()
f = Fernet(key)

password = f.encrypt(b"123")


passinput = input("Enter password: ")


if passinput == f.decrypt(password).decode():
    print("Correct password")

else:
    print("Incorrect password")
    exit()


x = "80 is rerererer"
print(f"{x}")