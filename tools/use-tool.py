#!/usr/bin/env python3
import os
import sys
import subprocess
import webbrowser
import time
import urllib.request
import json

TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_DIR = os.path.abspath(os.path.join(TOOLS_DIR, ".."))
ERROR_SHORTENER_SERVER = os.path.join(TOOLS_DIR, "error_shortener", "server.py")
SYNC_SCRIPT = os.path.join(TOOLS_DIR, "sync.py")
RESTORE_SCRIPT = os.path.join(TOOLS_DIR, "restore.py")

# ANSI Terminal Colors
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
MAGENTA = "\033[95m"
BOLD = "\033[1m"
RESET = "\033[0m"

def print_banner():
    print(f"\n{CYAN}{BOLD}======================================================={RESET}")
    print(f"{CYAN}{BOLD}           🛠️  VEDANT MALI - DEVELOPER TOOLS           {RESET}")
    print(f"{CYAN}{BOLD}======================================================={RESET}")
    print(f"  {GREEN}{BOLD}1.{RESET} ⚡ Error Shortener (Web App with Local Ollama)")
    print(f"  {GREEN}{BOLD}2.{RESET} 🔄 Sync Configuration Files")
    print(f"  {GREEN}{BOLD}3.{RESET} 📥 Restore Configuration Files")
    print(f"  {GREEN}{BOLD}4.{RESET} ❌ Exit")
    print(f"{CYAN}{BOLD}======================================================={RESET}")

def check_ollama_status():
    try:
        req = urllib.request.Request("http://localhost:11434/api/tags")
        with urllib.request.urlopen(req, timeout=2) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            models = [m.get("name") for m in data.get("models", []) if m.get("name")]
            return True, models
    except Exception:
        return False, []

def launch_error_shortener():
    print(f"\n{YELLOW}🔍 Checking local Ollama AI status...{RESET}")
    is_running, models = check_ollama_status()
    
    if is_running and models:
        print(f"{GREEN}✓ Local Ollama detected with model(s): {', '.join(models)}{RESET}")
    elif is_running:
        print(f"{YELLOW}⚠️ Local Ollama is running on http://localhost:11434, but no models were found.{RESET}")
        print(f"   Run 'ollama pull qwen2.5-coder:1.5b' to install a local model.")
    else:
        print(f"{YELLOW}⚠️ Ollama service not detected on http://localhost:11434.{RESET}")
        print(f"   Ensure Ollama is running (`ollama serve`).")

    print(f"\n{GREEN}🚀 Starting Error Shortener Web App on http://localhost:5050 ...{RESET}")
    
    # Launch server process
    proc = subprocess.Popen([sys.executable, ERROR_SHORTENER_SERVER])
    time.sleep(1.2)
    
    # Open browser automatically
    webbrowser.open("http://localhost:5050")

    print(f"{CYAN}{BOLD}-------------------------------------------------------{RESET}")
    print(f"{GREEN}{BOLD}⚡ Error Shortener is live at: http://localhost:5050{RESET}")
    print(f"{CYAN}   Press Ctrl+C or Enter to stop server & return to menu{RESET}")
    print(f"{CYAN}{BOLD}-------------------------------------------------------{RESET}\n")

    try:
        input()
    except (KeyboardInterrupt, EOFError):
        pass
    finally:
        print(f"\n{YELLOW}Stopping Error Shortener web server...{RESET}")
        proc.terminate()
        proc.wait()

def run_sync():
    print(f"\n{CYAN}🔄 Running Config Sync...{RESET}")
    subprocess.run([sys.executable, SYNC_SCRIPT])

def run_restore():
    print(f"\n{CYAN}📥 Running Config Restore...{RESET}")
    subprocess.run([sys.executable, RESTORE_SCRIPT])

def main():
    while True:
        print_banner()
        try:
            choice = input(f"{BOLD}Select an option [1-4]: {RESET}").strip()
            if choice == "1":
                launch_error_shortener()
            elif choice == "2":
                run_sync()
            elif choice == "3":
                run_restore()
            elif choice in ["4", "q", "quit", "exit"]:
                print(f"\n{GREEN}👋 Goodbye!{RESET}\n")
                sys.exit(0)
            else:
                print(f"\n{YELLOW}Invalid selection. Please choose 1, 2, 3, or 4.{RESET}")
        except (KeyboardInterrupt, EOFError):
            print(f"\n\n{GREEN}👋 Goodbye!{RESET}\n")
            sys.exit(0)

if __name__ == "__main__":
    main()
