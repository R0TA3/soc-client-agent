import psutil
import requests
import socket
import time
import platform

SERVER_URL = "http://192.168.56.101:5000/api/collect"
INTERVAL = 10   # seconds

def collect_data():
    return {
        "hostname": socket.gethostname(),
        "ip": socket.gethostbyname(socket.gethostname()),
        "os": platform.system(),
        "cpu": psutil.cpu_percent(interval=1),
        "ram": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage('/').percent,
        "process_count": len(psutil.pids())
    }

def send_data(data):
    try:
        requests.post(SERVER_URL, json=data, timeout=3)
        print("[+] Sent:", data)
    except Exception as e:
        print("[-] Error:", e)

while True:
    send_data(collect_data())
    time.sleep(INTERVAL)
