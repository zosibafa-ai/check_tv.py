import requests
import os

KEYWORDS = [
    "خانه به دوش",
    "متهم گریخت",
    "ترش و شیرین",
    "بزنگاه"
]

SOURCES = [
    {
        "name": "iFilm",
        "url": "https://en.ifilmtv.ir/Schedule/Index"
    }
]

TOKEN = os.environ.get("TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")


def send_message(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": text})


def main():
    found = []

    for source in SOURCES:
        try:
            html = requests.get(source["url"], timeout=15).text

            for k in KEYWORDS:
                if k in html:
                    found.append(f"📺 {k} → {source['name']}")

        except:
            pass

    if not found:
        return

    message = "🔔 سریال پیدا شد:\n\n" + "\n".join(found)

    cache_file = "/tmp/tv_cache.txt"

    last = ""
    try:
        with open(cache_file, "r") as f:
            last = f.read()
    except:
        pass

    if message != last:
        send_message(message)

        with open(cache_file, "w") as f:
            f.write(message)


if __name__ == "__main__":
    main()
