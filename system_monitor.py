import os
import platform
import datetime
import getpass

def main():
    print("---- SYSTEM INFO ----")
    
    now = datetime.datetime.now()
    print(f"Date & Time: {now.strftime('%Y-%m-%d %H:%M')}")

    
    hostname = platform.node()
    print(f"Hostname: {hostname}")

    
    python_version = platform.python_version()
    print(f"Python Version: {python_version}")

    
    files = os.listdir('.')
    print("Files in Directory:")
    for file in files:
        print(f"- {file}")

    print(f"Total number of files: {len(files)}")

    user = getpass.getuser()
    print(f"Current User: {user}")

    user_input = input("Enter something: ")
    print(f"You entered: {user_input}")

if __name__ == "__main__":
    main()
