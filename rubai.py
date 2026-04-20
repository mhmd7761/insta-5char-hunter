import requests, random, os, time
from concurrent.futures import ThreadPoolExecutor

# بيانات التليجرام
TOKEN = "8712712886:AAFVD_aNqeRNcG_9Bjo2B5wel-KRMyJn4ME"
ID = "719829268"

# النطاق المخصص
letters = "abcdefghij"
digits = "0123456789"
chars = letters + digits
extras = "._"

def load_proxies():
    if os.path.exists("proxies.txt"):
        with open("proxies.txt", "r") as f:
            return [line.strip() for line in f.readlines() if line.strip()]
    return []

all_proxies = load_proxies()

def generate_user():
    # القاعدة: 4 رموز، البداية والنهاية أحرف/أرقام، المنتصف يمكن أن يحتوي على . أو _
    start = random.choice(chars)
    middle1 = random.choice(chars + extras)
    middle2 = random.choice(chars + extras)
    end = random.choice(chars)
    return f"{start}{middle1}{middle2}{end}"

def check(user):
    global all_proxies
    if not all_proxies:
        print("⚠️ قائمة البروكسيات فارغة!")
        return

    proxy = random.choice(all_proxies)
    px = {"http": f"http://{proxy}", "https": f"http://{proxy}"}
    
    try:
        url = f"https://www.instagram.com/{user}/"
        # فحص الحالة بسرعة عالية
        r = requests.get(url, proxies=px, timeout=2)
        
        if r.status_code == 404:
            msg = f"🎯 متاح رباعي مخصص: @{user}"
            print(msg)
            requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage", 
                          json={"chat_id": ID, "text": msg})
        else:
            print(f"[-] Taken: {user}")
    except:
        pass

def start():
    print(f"🚀 تم تشغيل الصياد بـ {len(all_proxies)} بروكسي...")
    print(f"⚙️  الفحص: 50 يوزر/لحظة (رباعي مخصص)")
    
    # تنفيذ 50 خيط فحص متوازي
    with ThreadPoolExecutor(max_workers=50) as executor:
        while True:
            user = generate_user()
            executor.submit(check, user)

if __name__ == "__main__":
    start()
