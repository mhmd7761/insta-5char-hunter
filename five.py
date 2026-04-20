import requests, random, os, time
from concurrent.futures import ThreadPoolExecutor

# البيانات المسجلة مسبقاً في أسرار GitHub
TOKEN = os.getenv("TELEGRAM_TOKEN")
ID = os.getenv("TELEGRAM_ID")

letters = "abcdefghij"
digits = "0123456789"
chars = letters + digits
extras = "._"

def generate_user():
    start = random.choice(chars)
    middle1 = random.choice(chars + extras)
    middle2 = random.choice(chars + extras)
    end = random.choice(chars)
    return f"{start}{middle1}{middle2}{end}"

def check(user):
    try:
        url = f"https://www.instagram.com/{user}/"
        # السحاب لا يحتاج لبروكسيات يدوية غالباً لأن الـ IP يتغير تلقائياً
        r = requests.get(url, timeout=2)
        if r.status_code == 404:
            requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage", 
                          json={"chat_id": ID, "text": f"✅ صيد سحابي متاح: @{user}"})
    except: pass

def start():
    # فحص 100 يوزر في اللحظة على سيرفرات GitHub الهائلة
    with ThreadPoolExecutor(max_workers=100) as executor:
        while True:
            executor.submit(check, generate_user())

if __name__ == "__main__": start()

