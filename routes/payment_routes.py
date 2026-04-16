from flask import Blueprint, request, jsonify
from services.paystack import initiate_paystack_payment

payment = Blueprint('payment', __name__)

@payment.route('/paystack', methods=['POST'])
def pay_with_paystack():
    data = request.json
    email = data.get("email")
    amount = data.get("amount")

    response = initiate_paystack_payment(email, amount)
    return jsonify(response)