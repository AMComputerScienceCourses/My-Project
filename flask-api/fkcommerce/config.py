"""Application configuration module.

Defines settings for different environments: development and production.
Loads sensitive and environment-specific values from environment variables.
"""

import os

from sqlalchemy.engine.url import URL

# Absolute path to the base directory of the project
BASEDIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    """
    Base configuration class.

    Attributes:
        SECRET_KEY (str): Secret key for session management.
        FLASK_ENV (str): Flask environment ('development' or 'production').
        DEBUG (bool): Flag to enable/disable debug mode.
    """

    SECRET_KEY = os.getenv("SECRET_KEY")
    FLASK_ENV = os.getenv("FLASK_ENV")
    DEBUG = os.getenv("DEBUG")


class DevelopmenConfig(Config):
    """
    Development configuration class.

    Overrides base config with development-specific settings.
    Sets up PostgreSQL database connection and API documentation info.

    Attributes:
        SQLALCHEMY_DATABASE_URI (str): Database URI for development DB.
        APIFAIRY_TITLE (str): API documentation title.
        APIFAIRY_UI (str): API documentation UI (e.g., swagger_ui).
        APIFAIRY_VERSION (str): API version number.
    """

    DEBUG = True

    url_object = URL.create(
        "postgresql+psycopg2",
        username=os.getenv("DB_USERNAME"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
    )
    SQLALCHEMY_DATABASE_URI = url_object

    APIFAIRY_TITLE = "FKCOMMERCE Project"
    APIFAIRY_UI = "swagger_ui"
    APIFAIRY_VERSION = "1.0"


class ProductionConfig(Config):
    """
    Production configuration class.

    Overrides base config with production-specific settings.

    Attributes:
        FLASK_ENV (str): Set explicitly to 'production'.
        DEBUG (bool): Set to False for safety.
    """

    FLASK_ENV = "production"
    DEBUG = False
