from flask import Flask
from extensions import db, login_manager
from routes.auth import auth_bp
from routes.crops import crops_bp
from routes.livestock import livestock_bp
from routes.inventory import inventory_bp
from routes.weather import weather_bp
from routes.dashboard import dashboard_bp
import os

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'agro-secret-key-2024'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///agro_manager.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    app.register_blueprint(auth_bp)
    app.register_blueprint(crops_bp)
    app.register_blueprint(livestock_bp)
    app.register_blueprint(inventory_bp)
    app.register_blueprint(weather_bp)
    app.register_blueprint(dashboard_bp)

    with app.app_context():
        db.create_all()
        from utils.seed import seed_data
        seed_data()

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
