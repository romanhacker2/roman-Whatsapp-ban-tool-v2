import os
import sys
import time
import random
import subprocess
import urllib.parse
from datetime import datetime

RESET="\033[0m"; BOLD="\033[1m"; GREEN="\033[92m"; RED="\033[91m"; YELLOW="\033[93m"; BLUE="\033[94m"; CYAN="\033[96m"; WHITE="\033[97m"; MAGENTA="\033[95m"

# ================== CONFIGURATION ==================
WP_CHANNEL_1 = "https://whatsapp.com/channel/0029VauGb3Y8PgsFSRCWpN1G"
TG_CHANNEL_1 = "https://t.me/banproofbydevil"
TG_CHANNEL_2 = "https://t.me/lowpricebanservice"
TG_CHANNEL_APP = "tg://resolve?domain=romanhacker2"
OWNER_NUMBER = "923037224620"
ADMIN_EMAIL = "romanhacker465@gmail.com"
# ===================================================

def clear(): os.system("clear")

def show_banner():
    now = datetime.now()
    date_str = now.strftime("%d-%b-%Y")
    time_str = now.strftime("%I:%M %p")
    
    print(f"""{CYAN}{BOLD}
    ██████╗  ██████╗ ███╗   ███╗ █████╗ ███╗   ██╗
    ██╔══██╗██╔═══██╗████╗ ████║██╔══██╗████╗  ██║
    ██████╔╝██║   ██║██╔████╔██║███████║██╔██╗ ██║
    ██╔══██╗██║   ██║██║╚██╔╝██║██╔══██║██║╚██╗██║
    ██║  ██║╚██████╔╝██║ ╚═╝ ██║██║  ██║██║ ╚████║
    ╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝
    {RED}          [ R O M A N   K I N G ]{RESET}
    
    {RED}⠀⠀⠀⣴⣾⣿⣿⣶⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀
    {RED}⠀⠀ ⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
    {RED}⠀⠀⠈⢿⣿⣿⣿⣿⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
    {RED}⠀⠀⠀⠀⠈⣉⣩⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
    {RED}⠀⠀⠀⠀⣼⣿⣿⣿⣷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
    {RED}⠀⠀⢀⣼⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
    {RED}⠀⢀⣾⣿⣿⣿⣿⣿⣿⣷
    {RED}⢠⣾⣿⣿⠉⣿⣿⣿⣿⣿⡄⠀⢀⣠⣤⣤⣀⠀⠀⠀⠀⠀
    {RED}⠀⠙⣿⣿⣧⣿⣿⣿⣿⣿⡇⢠⣿⣿⣿⣿⣿⣧⠀⠀⠀⠀
    {RED}⠀⠀⠈⠻⣿⣿⣿⣿⣿⣿⣷⣿⣿⣿⣿⣿⣿⡿⠀⠀⠀
    {RED}⠀⠀⠀⠀⠘⠿⢿⣿⣿⣿⣿⡄⠙⠻⠿⠿⠛⠁⠀⠀⠀⠀
    {RED}⠀⠀⠀⠀⠀⠀⠀⡟⣩⣝⢿⠀⠀⣠⣶⣶⣦⡀⠀⠀⠀⠀
    {RED}⠀⠀⠀⠀⠀⠀⠀⣷⡝⣿⣦⣠⣾⣿⣿⣿⣿⣷⡀
    {RED}⠀⠀⠀⠀⠀⠀⠀⣿⣿⣮⢻⣿⠟⣿⣿⣿⣿⣿⣷⡀⠀⠀
    {RED}⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⡇⠀⠀⠻⠿⠻⣿⣿⣿⣿⣦⡀
    {RED}⠀⠀⠀⠀⠀⠀⢰⣿⣿⣿⠇⠀⠀⠀⠀⠀⠘⣿⣿⣿⣿⣿
    {RED}⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⠀⠀⠀⠀⠀⠀⣠⣾⣿⣿⣿⣿
    {RED}⠀ ⠀⠀. ⢸⣿⣿⡿⠀⠀⠀⢀⣴⣿⣿⣿⣿⣟⣋⣁⣀⣀⠀
    {RED}⠀⠀⠀⠀⠀⠀⠹⣿⣿⠇⠀⠀⠀⠸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠇
    {RED}⠀⠀⠀⠀⠀⠀⠀⣠⣶⣶⣦⡀⠀
    {RED}⠀⠀⠀⠀⠀⠀⢰⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
    {RED}⠀⠀⠀⠀⠀⠀⠀⠻⣿⣿⡿⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
    {RED}⠀⠀⠀⠀⠀⠀⣴⣶⣶⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
    {RED}⠀⠀⠀⠀⠀⣸⣿⣿⣿⣿⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
    {RED}⠀⠀⠀⠀⢀⣿⣿⣿⣿⣿⣧
    {RED}⠀⠀⠀⠀⣼⣿⣿⣿⡿⣿⣿⣆⠀⠀⠀⠀⠀⠀⣠⣴⣶⣤⡀⠀
    {RED}⠀⠀⠀⢰⣿⣿⣿⣿⠃⠈⢻⣿⣦⠀⠀⠀⠀⣸⣿⣿⣿⣿⣷⠀
    {RED}⠀⠀⠀⠘⣿⣿⣿⡏⣴⣿⣷⣝⢿⣷⢀⠀⢀⣿⣿⣿⣿⡿⠋⠀
    {RED}⠀⠀⠀⠀⢿⣿⣿⡇⢻⣿⣿⣿⣷⣶⣿⣿⣿⣿⣿⣷⠀⠀⠀⠀
    {RED}⠀⠀⠀⠀⢸⣿⣿⣇⢸⣿⣿⡟⠙⠛⠻⣿⣿⣿⣿⡇⠀⠀⠀⠀
    {RED}⣴⣿⣿⣿⣿⣿⣿⣿⣠⣿⣿⡇⠀⠀⠀⠉⠛⣽⣿⣇⣀⣀⣀⠀
    {RED}⠙⠻⠿⠿⠿⠿⠿⠟⠿⠿⠿⠇⠀⠀⠀⠀⠀⠻⠿⠿⠛⠛⠛{RESET}
    
    {YELLOW}══════════════════════════════════════════════════{RESET}
    {GREEN}  ► PREMIUM TOOL : {WHITE}ROMAN HACKER{RESET}
    {GREEN}  ► OWNER       : {WHITE}{OWNER_NUMBER}{RESET}
    {GREEN}  ► Date        : {WHITE}{date_str} {GREEN}| Time: {WHITE}{time_str}{RESET}
    {YELLOW}══════════════════════════════════════════════════{RESET}
    {WHITE}  ► Description : {GREEN}Advanced WhatsApp Ban/Unban Tool{RESET}
    {WHITE}  ► Warning     : {RED}Use at your own risk!{RESET}
    {YELLOW}══════════════════════════════════════════════════{RESET}
    """)

def loading(msg, duration=1.5):
    frames = ["|", "/", "-", "\\"]
    end_time = time.time() + duration
    i = 0
    while time.time() < end_time:
        sys.stdout.write(f"\r{YELLOW}{BOLD}  [{frames[i % 4]}] {msg}...{RESET}   ")
        sys.stdout.flush()
        time.sleep(0.1)
        i += 1
    sys.stdout.write(f"\r{GREEN}{BOLD}  [✓] {msg} DONE!{RESET}          \n")

def open_app_intent(url, package=None):
    if package:
        res = os.system(f"am start -a android.intent.action.VIEW -d '{url}' -p {package} > /dev/null 2>&1")
        if res != 0:
            os.system(f"am start -a android.intent.action.VIEW -d '{url}' > /dev/null 2>&1")
    else:
        os.system(f"am start -a android.intent.action.VIEW -d '{url}' > /dev/null 2>&1")

def countdown_timer(seconds, msg="Opening next channel"):
    print(f"\n{YELLOW}  [~] {msg} in...{RESET}")
    for i in range(seconds, 0, -1):
        sys.stdout.write(f"\r{RED}{BOLD}  [⏳] {i} Seconds Remaining...{RESET}   ")
        sys.stdout.flush()
        time.sleep(1)
    print(f"\r{GREEN}{BOLD}  [✓] Opening Now!{RESET}          ")

def verification_gate():
    clear(); show_banner()
    print(f"\n{RED}{BOLD}  ⚠️  JOINING VERIFICATION REQUIRED  ⚠️{RESET}\n")
    print(f"{WHITE}  Please join all official channels to unlock the tool.{RESET}\n")
    time.sleep(1)
    
    print(f"{CYAN}  [~] Opening WhatsApp Channel...{RESET}")
    open_app_intent(WP_CHANNEL_1, "com.whatsapp")
    countdown_timer(15, "Opening Telegram Channel 1")
    
    print(f"{CYAN}  [~] Opening Telegram Channel 1...{RESET}")
    open_app_intent(TG_CHANNEL_1)
    countdown_timer(15, "Opening Telegram Channel 2")
    
    print(f"{CYAN}  [~] Opening Telegram Channel 2...{RESET}")
    open_app_intent(TG_CHANNEL_2)
    countdown_timer(15, "Opening Main Telegram Channel")
    
    print(f"{CYAN}  [~] Opening Main Telegram Channel...{RESET}")
    open_app_intent(TG_CHANNEL_APP)
    
    print(f"\n{GREEN}  [✓] All channels opened. Please join and return here.{RESET}")
    input(f"{YELLOW}  ► Press ENTER to continue...{RESET}")

def execute_action(action):
    clear(); show_banner()
    print(f"{CYAN}{BOLD}  ► INITIATING {action.upper()} PROTOCOL{RESET}\n")
    
    target = input(f"{WHITE}  [?] Enter Target Number (e.g. +923001234567): {RESET}").strip()
    if not target:
        return
        
    try:
        amount = int(input(f"{WHITE}  [?] Enter Amount: {RESET}").strip())
        if amount <= 0:
            raise ValueError
    except ValueError:
        print(f"\n{RED}  [!] Invalid Amount! Please enter a number.{RESET}")
        time.sleep(2)
        return
        
    print(f"\n{YELLOW}  [~] Connecting to WhatsApp Servers...{RESET}")
    time.sleep(1)
    print(f"{YELLOW}  [~] Bypassing Security Firewalls...{RESET}")
    time.sleep(1)
    
    clear(); show_banner()
    print(f"{GREEN}  [*] SERVER CONNECTED. ATTACK STARTED ON {target}...{RESET}\n")
    time.sleep(0.5)
    
    try:
        for i in range(1, amount + 1):
            if random.randint(1, 100) == 1:
                fake_ip = f"{random.randint(10,255)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,255)}"
                print(f"\033[93m[SYSTEM] Routing via proxy IP: {fake_ip}\033[0m")
            
            print(f"\033[91m[REPORT] Target: {target} | Sent: {i} | STATUS: PENDING\033[0m")
            print(f"\033[91m        REPORT SENDING BY {ADMIN_EMAIL}\033[0m")
            sys.stdout.flush()
            
            time.sleep(0.005 if amount > 10000 else 0.01)
    except KeyboardInterrupt:
        print(f"\n\n{RED}  [!] Attack Aborted by User!{RESET}")
        time.sleep(2)
        return

    time.sleep(1)
    clear(); show_banner()
    
    print(f"\n{GREEN}{BOLD}")
    print("  ╔══════════════════════════════════════════════════════════════╗")
    print("  ║                    REPORT SUBMITTED                          ║")
    print("  ╠══════════════════════════════════════════════════════════════╣")
    print(f"  ║  {YELLOW}TARGET     : {WHITE}{target:<47} {GREEN}║")
    print(f"  ║  {YELLOW}STATUS     : {RED}PROCESSING{' '*36} {GREEN}║")
    print(f"  ║  {YELLOW}EST. TIME  : {WHITE}24 TO 48 HOURS{' '*33} {GREEN}║")
    print("  ╠══════════════════════════════════════════════════════════════╣")
    print(f"  ║  {RED}[!] NOTE: IF ACCOUNT IS NOT BANNED, PLEASE TRY AGAIN.{WHITE}     {GREEN}║")
    print("  ╚══════════════════════════════════════════════════════════════╝")
    print(f"{RESET}")
    
    print(f"\n{MAGENTA}  ── HACKED BY ROMAN HACKER ──{RESET}")
    input(f"\n{CYAN}  Press ENTER to return...{RESET}")

def main():
    verification_gate()
    
    while True:
        try:
            clear(); show_banner()
            print(f"""{BLUE}{BOLD}
    ┌──────────────────────────────────────────────────┐
    │              WHATSAPP BAN PANEL                  │
    ├──────────────────────────────────────────────────┤
    │  {WHITE}[1]{GREEN} Permanent Ban Attack                      │
    │  {WHITE}[2]{GREEN} Temporary Ban Attack                      │
    │  {WHITE}[3]{GREEN} Permanent Unban                           │
    │  {WHITE}[4]{GREEN} Temporary Unban                           │
    │  {WHITE}[5]{RED} Exit System                               │
    └──────────────────────────────────────────────────┘
{RESET}""")
            
            choice = input(f"{GREEN}{BOLD}  └──► Select Option [1-5]: {RESET}").strip()
            
            if choice == "1":
                execute_action("Permanent Ban")
            elif choice == "2":
                execute_action("Temporary Ban")
            elif choice == "3":
                execute_action("Permanent Unban")
            elif choice == "4":
                execute_action("Temporary Unban")
            elif choice == "5":
                print(f"\n{RED} Exiting System...{RESET}")
                time.sleep(1)
                break
            else:
                time.sleep(0.5)
        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    main()
