
import random
import string


passwords = {} 

#load existing password file
try:
    with open("passwords.txt", "r") as file:
        for line in file:
            website, password = line.strip().split(":")
            password[website] == passwords

except:
    pass

def generate_passwords():
    chars = string.ascii_letters + string.digits + "!@#$%&*^()_+-/"
    password = "".join(random.choice(chars) for _ in range(8))
    return password

while True:
    print("\n----PERSONAL PASSWORD MANAGER----")
    print("1. Save password")
    print("2. View password")
    print("3. Generate password")
    print("4. Delete website and Password")
    print("5. Exit")

    choice = input("enter your choice: ")

    if choice == "1":
        site = input("enter website: ")
        password = input("enter password: ")

        passwords[site]= password

        with open ("passwords.txt", "a") as file:
            file.write(f"{site}:{password}\n")

            print("Saved")


    elif choice == "2":
        if not passwords:
            print("No data found!")
        else:
            for site, password in passwords.items():
                print(site, ":", password)

    elif choice == "3":
        print("Generated password", generate_passwords())

    elif choice == "4":
        site = input("Enter Website You Want to Delete: ")

        if site in passwords:
            del passwords[site]
            print("Password Deleted!")

    elif choice == "5":
        print("Ok bye...")
        break

    else:
        print("Invalid input")