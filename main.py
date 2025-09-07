from colorama import Fore, Back, init, Style
import port_scanner
import password_checker
import file_checker
import log_analyzer

init()

def show_menu():
    print("===== CLI Cybersecurity Toolkit =====")
    print("1. Port Scanner")
    print("2. Password Strength Checker")
    print("3. File Integrity Checker")
    print("4. Log Analyzer")
    print("5. Exit")

def main():
    while True:
        show_menu()
        choice = int(input("Enter your choice: "))
        if choice == 1:
            # port scanner
            # test ip 127.0.0.1 
            # test port range 80 135
            port_scanner.start_scan()
        elif choice == 2:
            # password strength checker
            # test - password, Password123, P@assword123!
            password_checker.classify_password()
        elif choice == 3:
            # file integrity checker
            file_checker.start()
        elif choice == 4:
            # log analyzer
            log_analyzer.analyze_auth_log()
        elif choice == 5:
            # exit
            break
        else:
            print(Fore.RED + "invalid choice")

if __name__ == "__main__":
    main()