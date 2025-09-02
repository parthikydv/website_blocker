import time
from datetime import datetime as dt
# Set your system's hosts path
hosts_path = r"C:\Windows\System32\drivers\etc\hosts"  # Windows
# hosts_path = "/etc/hosts"  # Uncomment for Linux/Mac

redirect = "127.0.0.1"
websites = ["www.facebook.com", "facebook.com", "www.youtube.com", "youtube.com"]

while True:
    # Change these hours as needed
    start_hour = 8
    end_hour = 16

    now = dt.now()
    if dt(now.year, now.month, now.day, start_hour) < now < dt(now.year, now.month, now.day, end_hour):
        print("🔒 Working hours — Blocking websites...")
        with open(hosts_path, 'r+') as file:
            content = file.read()
            for site in websites:
                if site not in content:
                    file.write(f"{redirect} {site}\n")
    else:
        print("✅ Fun hours — Unblocking websites...")
        with open(hosts_path, 'r+') as file:
            lines = file.readlines()
            file.seek(0)
            for line in lines:
                if not any(site in line for site in websites):
                    file.write(line)
            file.truncate()
    time.sleep(10)  # Wait 10 seconds before checking again
