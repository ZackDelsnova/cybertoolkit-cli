from colorama import init, Fore, Style
import math
import re
import string

init()

def classify_password():
    while True:
        password = input("Enter password to check: ")
        if len(password) < 8:
            print(Fore.RED + "password too short")
            print(Style.RESET_ALL)
            continue

        charset = 0
        if re.search(r'[a-z]', password): charset += 26 # lower case
        if re.search(r'[A-Z]', password): charset += 26 # upper case
        if re.search(r'\d', password): charset += 10 # numbers
        if re.search(r'[!@#$%^&*(),.?":{}|<>]', password): charset += len(string.punctuation) # special characters

        if charset == 0:
            print(Fore.RED + "invalid password")
            print(Style.RESET_ALL)
            continue
        
        e = len(password) * math.log2(charset)

        if e < 40:
            print(Fore.RED + f"Weak ({e:.2f} bits)")
        elif e < 60:
            print(Fore.YELLOW +f"Medium ({e:.2f} bits)")
        else:
            print(Fore.GREEN + f"Strong ({e:.2f} bits)")
        print(Style.RESET_ALL)
        break
