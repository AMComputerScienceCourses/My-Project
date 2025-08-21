# apps/user/views.py
from flask import jsonify

from . import user_bp


@user_bp.route("/")
def index():
    return jsonify({"message": "Welcome to the user app!"})
