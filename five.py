import requests, random, string, os
from concurrent.futures import ThreadPoolExecutor

TOKEN = os.getenv("TELEGRAM_TOKEN")
ID = os.getenv("TELEGRAM_ID")

def fetch_proxies():
    try:
        r = requests.get("https://api.proxyscrape.com/v2/?request=getproxies&protocol=http&timeout=5000&country=all", timeout=10)
        return r.text.splitlines() if r.status_code == 200 else []
    except: return []

all_proxies = fetch_proxies()

def check(user):
    p = random.choice(all_proxies) if all_proxies else None
    px = {"http": f"http://{p}", "https": f"http://{p}"} if p else None
    try:
        r = requests.get(f"https://www.instagram.com/{user}/", proxies=px, timeout=1)
        if r.status_code == 404:
            requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage", json={"chat_id": ID, "text": f"💎 متاح خماسي: @{user}"})
            print(f"🎯 FOUND: {user}")
    except: pass

def start():
    print("🚀 Hunting 5-char (200 Threads)...")
    with ThreadPoolExecutor(max_workers=200) as ex:
        while True:
            batch = ["".join(random.choice(string.ascii_lowercase + string.digits) for _ in range(5)) for _ in range(500)]
            ex.map(check, batch)

if __name__ == "__main__": start()
