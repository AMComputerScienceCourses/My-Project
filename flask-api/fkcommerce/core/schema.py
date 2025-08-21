from core import ma


class CategorySchema(ma.Schema):
    """
    Schema for serializing and deserializing Category model instances.

    This schema defines the structure and validation rules for Category data
    during API interactions, ensuring the required fields are provided and
    serialized correctly.

    Attributes:
        id (Integer): Read-only unique identifier of the category.
        name (String): Name of the category (required).
        slug (String): URL-friendly unique slug for the category (required).
        is_active (Boolean): Status flag indicating if the category is active.
    """

    id = ma.Integer(dump_only=True)
    name = ma.String(required=True)
    slug = ma.String(required=True)
    is_active = ma.Boolean()
