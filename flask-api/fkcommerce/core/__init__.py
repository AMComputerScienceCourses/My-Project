"""Core application factory and extension initialization.

This module defines the Flask application factory function `createapp`,
initializes all Flask extensions, and registers API blueprints.
"""

import os

from apifairy import APIFairy
from dotenv import load_dotenv
from flask import Flask
from flask_marshmallow import Marshmallow
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

# Load environment variables from .env file
load_dotenv()

# Initialize Flask extensions without app context
database = SQLAlchemy()
db_migration = Migrate()
ma = Marshmallow()
apifairy = APIFairy()


def createapp(config_type=os.getenv("CONFIG_TYPE")):
    """
    Flask application factory.

    Args:
        config_type (str, optional): Configuration class path as a string.
            Defaults to value from CONFIG_TYPE environment variable.

    Returns:
        Flask: Configured Flask application instance.
    """
    app = Flask(__name__)

    # Load configuration from the specified config class
    app.config.from_object(config_type)

    # Initialize Flask extensions with the app instance
    initialize_extensions(app)

    # Register blueprints for API routes
    register_blueprint(app)

    return app


def initialize_extensions(app):
    """
    Initialize Flask extensions with the app instance.

    Args:
        app (Flask): The Flask application instance.
    """
    database.init_app(app)
    db_migration.init_app(app, database)
    ma.init_app(app)
    apifairy.init_app(app)

    # Import models to register with SQLAlchemy before first request
    import core.models  # noqa: F401


def register_blueprint(app):
    """
    Register API blueprints on the Flask app.

    Args:
        app (Flask): The Flask application instance.
    """
    from core.inventory_api import inventory_category_api_blueprint

    app.register_blueprint(inventory_category_api_blueprint, url_prefix="/api")
