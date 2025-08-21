from flask import Blueprint

inventory_category_api_blueprint = Blueprint("inventory_category_api", __name__)
"""
Blueprint for inventory category API endpoints.

This blueprint organizes all routes related to inventory category management,
such as creating, updating, and retrieving category data, under a common URL prefix.
"""

from . import routes  # noqa
