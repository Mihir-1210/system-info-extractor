import subprocess

def run_command(command):
    try:
        result = subprocess.check_output(command, shell=True, text=True)
        return result
    except subprocess.CalledProcessError:
        return "Error executing command"

def get_system_info():
    print("\n[+] SYSTEM INFORMATION\n")
    output = run_command("systeminfo")
    print(output)

def list_users():
    print("\n[+] USER ACCOUNTS\n")
    output = run_command("net user")
    print(output)

def wifi_profiles():
    print("\n[+] SAVED WIFI PROFILES\n")

    try:
        result = subprocess.check_output(
            "netsh wlan show profile",
            shell=True,
            text=True,
            encoding="utf-8",
            errors="ignore"
        )
        print(result)

    except Exception as e:
        print("Error fetching WiFi profiles:", e)

def save_to_file(data, filename):
    with open(filename, "w") as f:
        f.write(data)

def main():
    print("=== SYSTEM INFO EXTRACTOR ===")

    while True:
        print("\nChoose an option:")
        print("1. System Info")
        print("2. List Users")
        print("3. WiFi Profiles")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            get_system_info()
        elif choice == "2":
            list_users()
        elif choice == "3":
            wifi_profiles()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
