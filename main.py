import os
import shutil
import datetime
from pathlib import Path

# --- Core Paths ---
HOME = str(Path.home())
BASHRC_PATH = os.path.join(HOME, ".bashrc")
TT_CONFIG_PATH = os.path.join(HOME, ".termtweaker.sh")
BACKUP_DIR = os.path.join(HOME, ".termtweaker_backups")

# --- UI Colors ---
C_BLUE = "\033[94m"
C_CYAN = "\033[96m"
C_GREEN = "\033[92m"
C_WARN = "\033[93m"
C_RED = "\033[91m"
C_END = "\033[0m"

# ==========================================
# 1. ARCHITECTURE & BACKUP MANAGER
# ==========================================

def setup_environment():
    if not os.path.exists(BACKUP_DIR):
        os.makedirs(BACKUP_DIR)
        
    if not os.path.exists(TT_CONFIG_PATH):
        with open(TT_CONFIG_PATH, "w") as f:
            f.write("# TermTweaker Auto-Generated Configuration\n\n")
            
    with open(BASHRC_PATH, "r") as f:
        bashrc_content = f.read()
        
    if ".termtweaker.sh" not in bashrc_content:
        with open(BASHRC_PATH, "a") as f:
            f.write("\n# Source TermTweaker Configurations\n")
            f.write(f"if [ -f {TT_CONFIG_PATH} ]; then\n")
            f.write(f"    source {TT_CONFIG_PATH}\n")
            f.write("fi\n")

def create_backup():
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    b_bashrc = os.path.join(BACKUP_DIR, f"bashrc_{timestamp}.bak")
    b_tt = os.path.join(BACKUP_DIR, f"termtweaker_{timestamp}.bak")
    
    shutil.copy(BASHRC_PATH, b_bashrc)
    if os.path.exists(TT_CONFIG_PATH):
        shutil.copy(TT_CONFIG_PATH, b_tt)

# ==========================================
# 2. PROMPT MANAGER (New: Custom RGB)
# ==========================================

def set_custom_rgb_prompt():
    print(f"\n{C_CYAN}--- Custom RGB Prompt ---{C_END}")
    print("1. Go to https://rgbcolorpicker.com")
    print("2. Find your perfect color.")
    print("3. Enter the RGB values below (e.g., 255, 105, 180)")
    
    rgb_input = input(f"\n{C_WARN}Enter RGB: {C_END}").strip()
    
    try:
        # Strip out parentheses if the user accidentally copied them, then split
        rgb_input = rgb_input.replace('(', '').replace(')', '')
        r, g, b = [int(x.strip()) for x in rgb_input.split(',')]
        
        # Validate RGB range
        if not all(0 <= val <= 255 for val in (r, g, b)):
            print(f"{C_RED}[!] Error: RGB values must be between 0 and 255.{C_END}")
            return
            
        # The base prompt format: [user@hostname current_dir]$ 
        base_prompt = r"[\u@\h \W]\$ "
        
        # Build the True Color ANSI string. 
        # Note: We must wrap ANSI codes in \[ \] so bash calculates line wrapping correctly!
        ps1_export = f"export PS1='\\[\\e[38;2;{r};{g};{b}m\\]{base_prompt}\\[\\e[0m\\]'\n"
        
        # Read config, strip out old PS1 exports so they don't pile up, write new one
        with open(TT_CONFIG_PATH, "r") as f:
            lines = f.readlines()
            
        with open(TT_CONFIG_PATH, "w") as f:
            for line in lines:
                if not line.startswith("export PS1="):
                    f.write(line)
            f.write(ps1_export)
            
        # Print a preview directly in the terminal using the chosen color
        preview_color = f"\033[38;2;{r};{g};{b}m"
        print(f"\n{C_GREEN}[+] Prompt updated!{C_END}")
        print(f"Preview: {preview_color}[user@host ~]$ {C_END}")
        
    except ValueError:
        print(f"{C_RED}[!] Invalid format. Please enter exactly three numbers separated by commas (e.g., 50, 205, 50).{C_END}")

# ==========================================
# 3. ALIAS & PM MANAGERS (From previous version)
# ==========================================

def view_aliases():
    print(f"\n{C_CYAN}--- Managed Aliases ---{C_END}")
    with open(TT_CONFIG_PATH, "r") as f:
        lines = f.readlines()
    aliases = [line.strip() for line in lines if line.startswith("alias ")]
    if not aliases:
        print("No aliases found.")
        return []
    for idx, alias in enumerate(aliases, 1):
        print(f"{C_WARN}[{idx}]{C_END} {alias}")
    return aliases

def add_alias():
    name = input("Alias Name (e.g., ll): ").strip()
    cmd = input("Command (e.g., ls -la): ").strip()
    if name and cmd:
        new_alias = f"alias {name}='{cmd}'\n"
        with open(TT_CONFIG_PATH, "a") as f:
            f.write(new_alias)
        print(f"{C_GREEN}[+] Alias '{name}' added.{C_END}")

def delete_alias():
    aliases = view_aliases()
    if not aliases: return
    try:
        choice = int(input("\nEnter alias number to delete (0 to cancel): "))
        if choice == 0: return
        target = aliases[choice - 1]
        with open(TT_CONFIG_PATH, "r") as f:
            lines = f.readlines()
        with open(TT_CONFIG_PATH, "w") as f:
            for line in lines:
                if line.strip() != target:
                    f.write(line)
        print(f"{C_GREEN}[+] Deleted: {target}{C_END}")
    except (ValueError, IndexError):
        print(f"{C_RED}[!] Invalid selection.{C_END}")

# ==========================================
# MENU ROUTING
# ==========================================

def clear_console():
    print("\x1bc", end="")

def menuOptionFunction(function):
    clear_console()
    function()
    input()

def main():


    setup_environment()
    create_backup()
    
    while True:
        clear_console()
        print(f"\n{C_BLUE}===================================={C_END}")
        print(f"{C_GREEN}       TERMTWEAKER v1.2{C_END}")
        print(f"{C_GREEN}     created by -> VoldRax{C_END}")   
        print(f"{C_BLUE}===================================={C_END}")
        print("1. Set Custom RGB Prompt Color")
        print("2. View Aliases")
        print("3. Add Alias")
        print("4. Delete Alias")
        print("5. Exit")
        
        choice = input(f"\n{C_CYAN}Select an option:{C_END} ")
        
        if choice == '1':

            menuOptionFunction(set_custom_rgb_prompt)
        elif choice == '2':
           
            menuOptionFunction(view_aliases)

            view_aliases()
        elif choice == '3':
    
            menuOptionFunction(add_alias)

        elif choice == '4':
            menuOptionFunction(delete_alias)
        elif choice == '5':
            clear_console()
            print(f"\n{C_WARN}[!] Run 'source ~/.bashrc' or open a new terminal to apply changes.{C_END}")
            break
        else:
            clear_console()
            print(f"{C_RED}[!] Invalid choice.{C_END}")
            input()

if __name__ == "__main__":
    main()