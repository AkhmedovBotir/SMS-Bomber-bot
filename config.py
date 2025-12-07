import os
from aiogram import Bot
from aiogram.fsm.storage.memory import MemoryStorage
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

# SMS API URLs
SMS_API_URL1 = os.getenv("SMS_API_URL1")  # uybor.uz
SMS_API_URL2 = os.getenv("SMS_API_URL2")  # online-bozor.uz
SMS_API_URL3 = os.getenv("SMS_API_URL3")  # uybozortv.uz
SMS_API_URL4 = os.getenv("SMS_API_URL4")  # beshqozon.zoomda.uz
SMS_API_URL5 = os.getenv("SMS_API_URL5")  # alifshop.uz
SMS_API_URL6 = os.getenv("SMS_API_URL6")  # mediapark.uz
SMS_API_URL7 = os.getenv("SMS_API_URL7")  # click.uz
SMS_API_URL8 = os.getenv("SMS_API_URL8")  # express24.uz
SMS_API_URL9 = os.getenv("SMS_API_URL9")  # 100k.uz
SMS_API_URL10 = os.getenv("SMS_API_URL10")  # soff.uz
SMS_API_URL11 = os.getenv("SMS_API_URL11")  # bilgi.uz
SMS_API_URL12 = os.getenv("SMS_API_URL12")  # oqtepalavash.uz
SMS_API_URL13 = os.getenv("SMS_API_URL13")  # my.telegram.org

# Call API URLs
CALL_API_URL1 = os.getenv("CALL_API_URL1")  # click.uz

bot = Bot(token=BOT_TOKEN)
storage = MemoryStorage()
