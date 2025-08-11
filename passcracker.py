import bcrypt
import time
from datetime import datetime
from colorama import Fore, Style, init


init(autoreset=True)

def main():
    print(Fore.CYAN + "\n[ Password Cracker ]")
    start_time = time.time()
    print(Fore.YELLOW + f"Started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    
    try:
        with open("hash.txt", "rb") as f:
            stored_hash = f.read()
    except FileNotFoundError:
        print(Fore.RED + "Error: hash.txt not found! Run hashgen.py first.")
        return

    
    try:
        with open("password.txt", "r", encoding='utf-8') as f:
            passwords = [line.strip() for line in f]
    except FileNotFoundError:
        print(Fore.RED + "Error: password.txt not found!")
        return

    print(Fore.CYAN + f"\nLoaded {len(passwords)} passwords from wordlist.")
    attempts = 0

    # Try passwords
    for password in passwords:
        attempts += 1
        if bcrypt.checkpw(password.encode('utf-8'), stored_hash):
            elapsed = time.time() - start_time
            print(Fore.GREEN + f"\n[✅] Password found: {password}")
            print(Fore.YELLOW + f"Attempts: {attempts}")
            print(Fore.CYAN + f"Time taken: {elapsed:.2f} seconds")
            break
        else:
            print(Fore.RED + f"[❌] Tried: {password}")

    else:
        print(Fore.RED + "\nPassword not found in wordlist.")

if __name__ == "__main__":
    main()
