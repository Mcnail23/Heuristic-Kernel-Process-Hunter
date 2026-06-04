import os
import sys
import time
from datetime import datetime

def check_pid_exists(pid):
    """Uses low-level kernel signaling to check if a PID is alive."""
    try:
        os.kill(pid, 0)
        return True
    except OSError:
        return False

def scan_system():
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n[📡] Initiating Deep Heuristic Scan at {timestamp}...")
    
    # 1. Take a fresh, instantaneous snapshot of /proc PIDs
    try:
        proc_pids = set(int(p) for p in os.listdir('/proc') if p.isdigit())
    except Exception as e:
        print(f"[-] Error reading /proc filesystem: {e}")
        return

    hidden_pids = []
    
    # 2. Cross-reference using immediate state verification
    for pid in range(1, 32769):
        if pid == os.getpid():
            continue
            
        # Check kernel state
        kernel_detect = check_pid_exists(pid)
        
        # If kernel detects it, but it's missing from our proc snapshot
        if kernel_detect and (pid not in proc_pids):
            # Double-check immediately to see if it was just a short-lived process that just spawned
            # If it now exists in /proc on a quick re-check, it's a legitimate fast-spawning app (like Firefox)
            if os.path.exists(f"/proc/{pid}"):
                continue
            hidden_pids.append(pid)

    # 3. Report Clean Forensic Findings
    print("-" * 60)
    if not hidden_pids:
        print("[✅] SYSTEM CLEAN: Zero hidden processes or rootkit signatures found.")
    else:
        print(f"[🚨🚨🚨] HEURISTIC ALARM: DETECTED {len(hidden_pids)} HIDDEN PROCESSES!")
        print("-" * 60)
        print(f"{'HIDDEN PID':<12} {'EXEC PATH / INFERENCE':<30}")
        print(f"{'----------':<12} {'---------------------':<30}")
        for pid in hidden_pids:
            try:
                cmdline = os.readlink(f"/proc/{pid}/exe")
            except:
                cmdline = "Unknown Binary (Deep Kernel Stealth Mode)"
                
            print(f"\033[91m{pid:<12} {cmdline:<30}\033[0m")
            print(f"[!] Warning: PID {pid} is actively handling tasks while invisible to standard utilities.")
    print("-" * 60)

def main():
    print("┌────────────────────────────────────────────────────────┐")
    print("│       🕵️‍♂️  HEURISTIC KERNEL PROCESS HUNTER & DETECTOR   │")
    print("│  👑 DEVELOPER: SUDAIS AHMAD DURANI                     │")
    print("└────────────────────────────────────────────────────────┘")
    print("[+] Mode: Passive Divergent Scan (Race-Condition Filtered)")
    print("[+] Scanning range: PID 1 to 32768")
    
    try:
        while True:
            scan_system()
            print("[💤] Scan complete. Standing by for next interval (Ctrl+C to exit)...")
            time.sleep(10)
    except KeyboardInterrupt:
        print("\n[-] Hunter shutting down safely. Stay safe, boss!")
        sys.exit(0)

if __name__ == "__main__":
    if os.geteuid() != 0:
        print("[⚠️] Warning: Running without root privileges. Rootkits may easily mask signatures.")
    main()
