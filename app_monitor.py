import time
import os
import psutil

def check_program_running(target_process_name):
    for process in psutil.process_iter(['name']):
        try:
            if process.info['name'].lower() == target_process_name.lower():
                return True
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue
    return False

target_app = "notepad.exe"  

print(f"🚀 Starting Monitoring Agent for: {target_app}")
print("Press Ctrl+C in the terminal to stop the agent.\n")

was_running_last_check = True  

while True:
    is_running_now = check_program_running(target_app)
    
    if is_running_now:
        print(f"[STATUS] {target_app} is running normally.", end="\r")
        was_running_last_check = True
    else:
        if was_running_last_check:
            print(f"\n ALERT: {target_app} has stopped running! Time: {time.strftime('%H:%M:%S')}")
            os.system('echo \a') 
        was_running_last_check = False
        
    time.sleep(3)