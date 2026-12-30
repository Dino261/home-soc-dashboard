import subprocess, time, os
from datetime import datetime as dt

SUSPICIOUS = ["keylog", "spy", "stealer", "hack"]

def check_firewall():
    try:
        out = subprocess.check_output("netsh advfirewall show allprofiles state", shell=True, text=True)
        return out.count("ON") >= 3
    except Exception:
        return False

def check_processes():
    try:
        out = subprocess.check_output("tasklist", shell=True, text=True)
    except Exception:
        return []
    return [l for l in out.splitlines() if any(w in l.lower() for w in SUSPICIOUS)]

def dashboard():
    fw, procs = check_firewall(), check_processes()
    alerts = len(procs) + (0 if fw else 1)
    now = dt.now().strftime("%H:%M:%S")
    print("=" * 54)
    print(f"   HOME SOC DASHBOARD   {now}")
    print("=" * 54)
    print(f"Firewall    : {'ON' if fw else 'OFF'}")
    print(f"Suspicious  : {len(procs)} process(es)")
    for p in procs: print(f"  - {p}")
    print(f"Total alerts: {alerts}")
    print(f"Status      : {'ALERT' if alerts else 'CLEAR'}")
    print("=" * 54)

if __name__ == "__main__":
    for i in range(5):
        os.system("cls")
        dashboard()
        if i < 4: print("\nRefreshing in 2 seconds...")
        time.sleep(2)