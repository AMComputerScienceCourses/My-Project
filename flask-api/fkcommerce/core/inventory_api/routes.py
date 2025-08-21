from apifairy import response

from core.models import Category
from core.schema import CategorySchema

from . import inventory_category_api_blueprint

category_schema = CategorySchema(many=True)


@inventory_category_api_blueprint.route("/category", methods=["GET", "POST"])
@response(category_schema)
def category():
    """
    Handle GET and POST requests for categories.

    GET: Retrieve a list of all categories.
    POST: (To be implemented) Create a new category.

    Returns:
        List of Category objects serialized using CategorySchema.
    """
    return Category.object.all()


""" End of try flask tutorial. You are an amazing teacher! """
