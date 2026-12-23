
import secrets
import string
import math

# =====================================
# GUARDWORD v1.0
# Advanced Password Generator
# =====================================

GREEN = "\033[92m"
CYAN = "\033[96m"
RED = "\033[91m"
RESET = "\033[0m"


def banner():
    print(GREEN + r"""
   ____ _   _    _    ____  ____  
  / ___| | | |  / \  |  _ \|  _ \ 
 | |  _| | | | / _ \ | |_) | | | |
 | |_| | |_| |/ ___ \|  _ <| |_| |
  \____|\___//_/   \_\_| \_\____/ 
""" + RESET)

    print(GREEN + "          GUARDWORD v1.0" + RESET)
    print("       ADVANCED PASSWORD GENERATOR\n")


def ask_yes_no(question):
    while True:
        answer = input(question + " [Y/N]: ").strip().lower()

        if answer in ("y", "n"):
            return answer == "y"

        print("Please enter Y or N.")


def generate_password():
    print("\n========== PASSWORD CONFIGURATION ==========")

    groups = []

    if ask_yes_no("Uppercase letters"):
        groups.append(string.ascii_uppercase)

    if ask_yes_no("Lowercase letters"):
        groups.append(string.ascii_lowercase)

    if ask_yes_no("Numbers"):
        groups.append(string.digits)

    if ask_yes_no("Special characters"):
        groups.append("!@#$%^&*()-_=+[]{}?")

    if not groups:
        print(RED + "Select at least one character group!" + RESET)
        return None

    while True:
        try:
            length = int(input("Password length: "))

            if length < len(groups) or length > 256:
                print(f"Length must be between {len(groups)} and 256.")
                continue

            break

        except ValueError:
            print("Enter a valid number.")

    # Ensure every selected group is represented.
    password_chars = [
        secrets.choice(group) for group in groups
    ]

    # Fill remaining positions securely.
    pool = "".join(groups)

    for _ in range(length - len(password_chars)):
        password_chars.append(secrets.choice(pool))

    # Randomize character positions.
    secrets.SystemRandom().shuffle(password_chars)

    password = "".join(password_chars)

    print("\n" + GREEN + "PASSWORD GENERATED!" + RESET)
    print(CYAN + password + RESET)

    # Approximate entropy estimate.
    entropy = length * math.log2(len(set(pool)))

    print(f"\nEstimated entropy: {entropy:.1f} bits")

    return password


def copy_password(password):
    if not password:
        print("Generate a password first.")
        return

    try:
        import pyperclip

        pyperclip.copy(password)

        print(GREEN + "Password copied to clipboard!" + RESET)

    except Exception:
        print(RED + "Clipboard unavailable." + RESET)
        print("Check pyperclip and your clipboard provider.")


def main():
    password = None

    while True:
        banner()

        print("[1] START")
        print("[0] EXIT")

        choice = input("\nSelect: ").strip()

        if choice == "1":

            password = generate_password()

            if password:

                while True:
                    print("\n========== GUARDWORD ==========")
                    print("[C] Copy password")
                    print("[R] Generate another")
                    print("[0] Main menu")

                    action = input("\nSelect: ").strip().lower()

                    if action == "c":
                        copy_password(password)

                    elif action == "r":
                        password = generate_password()

                        if password is None:
                            break

                    elif action == "0":
                        break

                    else:
                        print("Invalid option.")

            input("\nPress Enter to continue...")

        elif choice == "0":
            print(GREEN + "Goodbye!" + RESET)
            break

        else:
            print(RED + "Invalid option." + RESET)


if __name__ == "__main__":
    main()
