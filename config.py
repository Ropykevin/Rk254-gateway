import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")

    # Payment keys (fill later)
    PAYSTACK_SECRET = os.getenv("PAYSTACK_SECRET_KEY")
    MPESA_CONSUMER_KEY = os.getenv("MPESA_CONSUMER_KEY_ID")
    MPESA_CONSUMER_SECRET = os.getenv("MPESA_CONSUMER_SECRET_KEY")