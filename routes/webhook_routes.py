from flask import Blueprint, request

webhook = Blueprint('webhook', __name__)

@webhook.route('/paystack', methods=['POST'])
def paystack_webhook():
    payload = request.json
    print("Webhook received:", payload)

    # Later: verify and update payment status
    return "OK", 200