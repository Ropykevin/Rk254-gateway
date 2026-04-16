import requests
from config import Config

def initiate_paystack_payment(email, amount):
    url = "https://api.paystack.co/transaction/initialize"

    headers = {
        "Authorization": f"Bearer {Config.PAYSTACK_SECRET}",
        "Content-Type": "application/json"
    }

    data = {
        "email": email,
        "amount": amount * 100  # Paystack uses kobo
    }

    response = requests.post(url, json=data, headers=headers)
    return response.json()