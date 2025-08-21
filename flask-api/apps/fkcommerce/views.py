# apps/fkcommerce/views.py
from flask import jsonify

from . import fkcommerce_bp


@fkcommerce_bp.route("/")
def index():
    return jsonify({"message": "Welcome to the fkcommerce app!"})
