import requests
import socket
import time
import os
from colorama import Fore, Style, init
import pyfiglet

# Initialize colorama
init(autoreset=True)

FIREWALL_ADDRESS = "http://192.168.1.1/8090"
USERNAME = "2025"
PASSWORD = "P@2025"

# Function to clear console
def clear():
    os.system("cls" if os.name == "nt" else "clear")

# Banner
def banner():
    clear()
    ascii_banner = pyfiglet.figlet_format("Auto Login")
    print(Fore.GREEN + ascii_banner)
    print(Fore.LIGHTGREEN_EX + "------------------------------------------")
    print(Fore.LIGHTGREEN_EX + "        Program Made by HuskyGuy 🚀")
    print(Fore.LIGHTGREEN_EX + "------------------------------------------\n")

def is_connected():
    try:
     
        print(Fore.YELLOW + "[*] Checking internet status...")
        print("Google :-0",(requests.get("https://www.google.com", timeout=3)))      
        print(Fore.GREEN + "[+] Already Connected to the Internet ✅")
        return True
    except OSError:
        return False

def login():
    url = f"http://192.168.1.1:8090/login.xml"
    payload = {
        "mode": "191",
        "username": USERNAME,
        "password": PASSWORD
    }
    try:
        print(Fore.CYAN + "[*] Attempting to login...")
        r = requests.post(url, data=payload)
        time.sleep(1.5)
        if r.status_code == 200:
            print(Fore.GREEN + "[+] Successfully Connected to the Internet ✅")
        else:
            print(Fore.RED + "[!] ERROR!!! CHECK WIFI SETTINGS ⚠️")
    except Exception as e:
        print(Fore.RED + f"[!] ERROR: {e}")

if __name__ == "__main__":
    banner()
    b= is_connected()

    if b == True:
        print(Fore.GREEN + "[+] Status: ONLINE ✅")
    else:
       
        print(Fore.RED + "[!] Not connected, trying to login...\n")
        login()
        print(requests.get("https://www.google.com", timeout=3))
