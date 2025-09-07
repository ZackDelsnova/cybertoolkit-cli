from colorama import Fore, Back, init, Style
import hashlib
import json
import os

init()

HASH_STORE = "file_checker\\hashes.json"

# calculate hash with hashlib 
def calculate_hash(file_path):
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(4096):
            sha256.update(chunk)
    return sha256.hexdigest()

def load_hash():
    if not os.path.exists(HASH_STORE):
        return {}
    with open(HASH_STORE, "r") as f:
        return json.load(f)

def save_hash(hashes):
    with open(HASH_STORE, "w") as f:
        json.dump(hashes, f, indent=4)

def add_file():
    file_path = file_input()
    hashes = load_hash()
    file_hash = calculate_hash(file_path)
    hashes[file_path] = file_hash
    save_hash(hashes)
    print(Fore.GREEN + f" saved hash for {file_path} : {file_hash}")
    print(Style.RESET_ALL)

def check_file():
    file_path = file_input()
    hashes = load_hash()
    if file_path not in hashes:
        print(Fore.RED + f" no saved hash for {file_path} | run 'add' first")
        print(Style.RESET_ALL)
        return
    current_hash = calculate_hash(file_path)
    if current_hash == hashes[file_path]:
        print(Fore.GREEN + f" {file_path} is fine")
        print(Style.RESET_ALL)
    else:
        print(Fore.YELLOW + f" {file_path} modified")
        print(f" expected: {hashes[file_path]}")
        print(Fore.RED + f" found: {current_hash}")
        print(Style.RESET_ALL)

def list_file():
    hashes = load_hash()
    if not hashes:
        print("no files are currently tracked")
        return
    print(" [tracked file] ")
    for path, h in hashes.items():
        print(f" - {path} : {h}")

def remove_file():
    file_path = file_input()
    hashes = load_hash()
    if file_path in hashes:
        del hashes[file_path]
        save_hash(hashes)
        print(f"removed {file_path} from tracking")
    else:
        print(f" {file_path} not found in tracking list")

def file_input():
    return input("Enter file path: ")

def show_menu():
    print("=== File Integrity Checker ===")
    print("1. Add file")
    print("2. Check file")
    print("3. List file")
    print("4. Remove file")
    print("5. Back")

def start():
    while True:
        show_menu()
        choice = int(input("Enter choice: "))
        if choice == 1:
            add_file()
        elif choice == 2:
            check_file()
        elif choice == 3:
            list_file()
        elif choice == 4:
            remove_file()
        elif choice == 5:
            break
        else:
            print("Invalid choice")
