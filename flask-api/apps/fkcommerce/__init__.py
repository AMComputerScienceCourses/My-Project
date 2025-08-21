# apps/fkcommerce/__init__.py
from flask import Blueprint

fkcommerce_bp = Blueprint("fkcommerce", __name__)

# Import views and models to register routes and models
from . import views  # noqa
