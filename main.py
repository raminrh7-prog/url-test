import requests
import re

url = "https://www.tala.ir/price/18k"

try:
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
    html = r.text
    
    # پیدا کردن آخرین قیمت
    match = re.search(r'آخرین قیمت\s*([\d,]+)', html)
    if match:
        last_price = match.group(1)
        print("آخرین قیمت:", last_price)
    else:
        print("قیمت پیدا نشد")

except Exception as e:
    print("خطا در دریافت:", e)
