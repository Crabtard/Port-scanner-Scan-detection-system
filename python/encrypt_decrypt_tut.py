from cryptography.fernet import Fernet



#need to save key so it wont create a new key every time

try:
    with open("mykey.key", "rb") as key_file: 
        
        KEY = key_file.read()
        if len(KEY) == 0:
            print("Key does not exist. Creating new key.")
            # Save the key to a file
            key = Fernet.generate_key()
            file = open('mykey.key', 'wb')
            file.write(key)
            file.close()

        else:
            print("Key exists. Using existing key.")

except FileNotFoundError:
    print("Key file not found. Creating new key.")
    with open("mykey.key", "a+b") as key_file: 
        
        KEY = key_file.read()
        if len(KEY) == 0:
            print("Key does not exist. Creating new key.")
            # Save the key to a file
            key = Fernet.generate_key()
            file = open('mykey.key', 'wb')
            file.write(key)
            file.close()
    



if __name__ == "__main__":
   

    #print(KEY)
    f = Fernet(KEY)

    enc = f.encrypt(b"hello world")
    print("Encrypted:", enc)


    dec = f.decrypt(enc).decode()
    print("Decrypted: ", dec)



#make an encrypt and decypt method here so can be used in the port scanner class to encrypt and decrypt the results of the scan
#https://www.youtube.com/watch?v=H8t4DJ3Tdrg
#make a method in the portscanner class to append results to a list and then return the list at the end of the scan to make it easier to read