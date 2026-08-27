from SmartApi import SmartConnect
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("ANGEL_API_KEY")
CLIENT_CODE = os.getenv("ANGEL_CLIENT_CODE")    
PASSWORD = os.getenv("ANGEL_PASSWORD")

smartApi = SmartConnect(api_key=API_KEY)

otp = input("Enter TOTP:")

data = smartApi.generateSession(
    CLIENT_CODE,
    PASSWORD,
    otp
)

print(data)