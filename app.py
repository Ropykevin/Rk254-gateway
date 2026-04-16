from flask import Flask
from config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Register routes
    from routes.main_routes import main
    from routes.payment_routes import payment
    from routes.webhook_routes import webhook

    app.register_blueprint(main)
    app.register_blueprint(payment, url_prefix="/pay")
    app.register_blueprint(webhook, url_prefix="/webhook")

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)