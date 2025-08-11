import bcrypt
from datetime import datetime
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

def main():
    print(Fore.CYAN + "\n[ Password Hash Generator ]")
    print(Fore.YELLOW + f"Started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    password = input(Fore.GREEN + "\nEnter the password to hash: ").encode('utf-8')

    # Generate bcrypt hash
    hashed = bcrypt.hashpw(password, bcrypt.gensalt())

    # Save to file
    with open("hash.txt", "wb") as f:
        f.write(hashed)

    print(Fore.CYAN + "\nPassword hashed successfully!")
    print(Fore.YELLOW + f"Hash saved to hash.txt at {datetime.now().strftime('%H:%M:%S')}")

if __name__ == "__main__":
    main()

