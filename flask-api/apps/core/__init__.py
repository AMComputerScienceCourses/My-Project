# app.py
import os

from dotenv import load_dotenv
from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

load_dotenv()

# Initialize extensions
database = SQLAlchemy()
migrate = Migrate()


def createapp(config_object=os.getenv("CONFIG_TYPE", "config.DevelopmenConfig")):
    app = Flask(__name__)
    app.config.from_object(config_object)

    # Initialize extensions with the app
    database.init_app(app)
    migrate.init_app(app, database)

    # Import and register blueprints from all apps
    from user import user_bp

    from fkcommerce import fkcommerce_bp

    app.register_blueprint(fkcommerce_bp, url_prefix="/fkcommerce")
    app.register_blueprint(user_bp, url_prefix="/user")

    return app


if __name__ == "__main__":
    app = createapp()
    app.run(debug=app.config.get("DEBUG", True))
