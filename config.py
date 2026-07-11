import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("8917034494:AAGzXjz-oRH1Bce7Xr1KOk2KY7vWest10ts", "8917034494:AAGzXjz-oRH1Bce7Xr1KOk2KY7vWest10ts")
ADMIN_IDS = [int(id) for id in os.getenv("@Nomis_Config", "8874512470").split(",")]

DATABASE_PATH = "data/bot.db"

CARD_NUMBER = "6219861949228356"
CARD_HOLDER = "امير هادي"
PAYMENT_DESCRIPTION = """
💳 برای خرید اشتراک:

1️⃣ مبلغ را به شماره کارت زیر واریز کنید
2️⃣ عکس رسید را ارسال کنید
3️⃣ پس از تأیید، کانفیگ برای شما ارسال می‌شود

⏱ زمان بررسی: حداکثر 2 ساعت
"""

PLANS = {
    "1month": {"name": "1 ماهه", "price": 50000, "duration": 30},
    "3month": {"name": "3 ماهه", "price": 135000, "duration": 90},
    "6month": {"name": "6 ماهه", "price": 250000, "duration": 180},
    "12month": {"name": "12 ماهه", "price": 450000, "duration": 365},
}
