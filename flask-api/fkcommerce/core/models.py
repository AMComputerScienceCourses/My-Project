"""
Models for product inventory system.

This module defines SQLAlchemy ORM models for managing product categories,
products, and product lines in an e-commerce system. It includes:

- `Category`: Represents a product category, which may be hierarchical.
- `Product`: Represents a product with metadata and status information.
- `ProductLine`: Represents a variant or SKU of a product with price, stock, and weight.

Each model uses PostgreSQL-compatible types and default values to ensure
robust data management.

Classes
-------

Category
    Represents a product category with a name, slug, and optional parent category.

Product
    Represents an individual product, including description, status, and category association.

ProductLine
    Represents a variant of a product with pricing, SKU, stock quantity, and other attributes.
"""

import uuid

from sqlalchemy import (
    DECIMAL,
    Boolean,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    text,
)
from sqlalchemy.dialects.postgresql import UUID

from core import database as db


class Category(db.Model):
    """
    Category model for organizing products into a hierarchy.

    Attributes:
        id (int): Primary key.
        name (str): Category name (unique, required).
        slug (str): URL-friendly identifier (unique, required).
        is_active (bool): Status flag for whether the category is active.
        parent_id (int): Optional self-referential foreign key to support nested categories.
    """

    __tablename__ = "category"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True, nullable=False)
    slug = Column(String(200), unique=True, nullable=False)
    is_active = Column(Boolean, default=False)
    parent_id = Column(Integer, ForeignKey("category.id"))

    def __repr__(self):
        return f"<Name: {self.name}>"


class Product(db.Model):
    """
    Product model representing an individual sellable item.

    Attributes:
        id (int): Primary key.
        pid (UUID): Public-facing product ID.
        name (str): Product name (unique, required).
        slug (str): URL-friendly identifier (unique, required).
        description (str): Textual description of the product.
        is_digital (bool): Whether the product is digital (non-physical).
        created_at (datetime): Timestamp when the product was created.
        update_at (datetime): Timestamp when the product was last updated.
        is_active (bool): Flag to indicate if the product is active.
        stock_status (str): Stock status (e.g., "OUT_OF_STOCK").
        category_id (int): Foreign key to Category.
        seasonal_event_id (int): Optional foreign key for seasonal promotions.
    """

    __tablename__ = "product"

    id = Column(Integer, primary_key=True)
    pid = Column(
        UUID(as_uuid=True),
        unique=True,
        nullable=False,
        server_default=text("uuid_generate_v4()"),
    )
    name = Column(String(100), unique=True, nullable=False)
    slug = Column(String(200), unique=True, nullable=False)
    description = Column(Text)
    is_digital = Column(Boolean, default=False)
    created_at = Column(DateTime, server_default=db.text("CURRENT_TIMESTAMP"))
    update_at = Column(
        DateTime, server_default=db.text("CURRENT_TIMESTAMP"), onupdate=db.func.now()
    )
    is_active = Column(Boolean, default=False)
    stock_status = Column(String(100), default="OUT_OF_STOCK")
    category_id = Column(Integer, ForeignKey("category.id"))
    seasonal_event_id = Column(Integer, ForeignKey("seasonal_event.id"), nullable=True)

    def __repr__(self):
        return f"<Name: {self.name}>"


class ProductLine(db.Model):
    """
    ProductLine model representing a specific variant or SKU of a product.

    Attributes:
        id (int): Primary key.
        price (Decimal): Price of the product line.
        sku (UUID): Unique stock keeping unit identifier.
        stock_qty (int): Quantity of items in stock.
        is_active (bool): Flag to indicate if the SKU is active.
        order (int): Display or sorting order.
        weight (float): Weight of the product in standard units.
        created_at (datetime): Timestamp when this line was created.
        product_id (int): Foreign key to associated Product.
    """

    __tablename__ = "product_line"

    id = Column(Integer, primary_key=True)
    price = Column(DECIMAL(5, 2))
    sku = Column(UUID(as_uuid=True), default=uuid.uuid4)
    stock_qty = Column(Integer, default=0)
    is_active = Column(Boolean, default=False)
    order = Column(Integer)
    weight = Column(Float)
    created_at = Column(DateTime, server_default=db.text("CURRENT_TIMESTAMP"))
    product_id = Column(Integer, ForeignKey("product.id"))

    def __repr__(self):
        return f"ProductLine {self.id}"


"""
Extended product and inventory models for the FKCommerce system.

This module contains additional SQLAlchemy ORM models that extend the
e-commerce system to support:

- Product images linked to specific product lines.
- Seasonal events for time-based promotions.
- Attribute and attribute values for product variations.
- Product types and their hierarchical relationships.
- Many-to-many relationships between products and product types.
- Many-to-many relationships between product lines and attribute values.

These models enhance the flexibility of product representation and allow for
complex product configurations and filtering options.

Classes
-------

ProductImage
    Stores images for individual product lines with alternative text and ordering.

SeasonalEvent
    Represents promotional events occurring within a specific time frame.

Attribute
    Represents a characteristic or property applicable to products (e.g., size, color).

AttributeValue
    Represents a specific value for a given attribute.

ProductType
    Categorizes products by type, allowing nesting via parent-child relationships.

Product_ProductType
    Association table for many-to-many relationships between products and product types.

ProductLine_AttributeValue
    Association table linking product line variants to attribute values.
"""


class ProductImage(db.Model):
    """
    Represents an image related to a specific product line.

    Attributes:
        id (int): Primary key.
        alternative_text (str): Description for accessibility and SEO.
        url (str): Link to the image resource.
        order (int): Determines display order.
        product_line_id (int): Foreign key to associated ProductLine.
    """

    __tablename__ = "product_image"

    id = Column(Integer, primary_key=True)
    alternative_text = Column(String())
    url = Column(String)
    order = Column(Integer)
    product_line_id = Column(Integer, ForeignKey("product_line.id"))

    def __repr__(self):
        return f"ProductImage {self.id}"


class SeasonalEvent(db.Model):
    """
    Represents a marketing event or promotion within a date range.

    Attributes:
        id (int): Primary key.
        start_date (datetime): Start of the promotional period.
        end_date (datetime): End of the promotional period.
        name (str): Unique name of the event.
    """

    __tablename__ = "seasonal_event"

    id = Column(Integer, primary_key=True)
    start_date = Column(DateTime)
    end_date = Column(DateTime)
    name = Column(String(100), unique=True)

    def __repr__(self):
        return f"SeasonalEvent {self.id}"


class Attribute(db.Model):
    """
    Defines a product attribute, such as color or size.

    Attributes:
        id (int): Primary key.
        name (str): Name of the attribute.
        description (str): Optional text description of the attribute.
    """

    __tablename__ = "attribute"

    id = Column(Integer, primary_key=True)
    name = Column(String(200))
    description = Column(Text)

    def __repr__(self):
        return self.name


class AttributeValue(db.Model):
    """
    Represents a possible value for a specific attribute.

    Attributes:
        id (int): Primary key.
        attribute_value (str): Value for the attribute.
        attribute_id (int): Foreign key linking to the Attribute.
    """

    __tablename__ = "attribute_value"

    id = Column(Integer, primary_key=True)
    attribute_value = Column(String)
    attribute_id = Column(Integer, ForeignKey("attribute.id"))

    def __repr__(self):
        return self.attribute_value


class ProductType(db.Model):
    """
    Categorizes products into types and supports nesting.

    Attributes:
        id (int): Primary key.
        name (str): Name of the product type.
        parent_id (int): Foreign key for parent type (for nested types).
    """

    __tablename__ = "product_type"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    parent_id = Column(Integer, ForeignKey("product_type.id"))

    def __repr__(self):
        return self.name


class Product_ProductType(db.Model):
    """
    Association table between products and product types (many-to-many).

    Attributes:
        id (int): Primary key.
        product_id (int): Foreign key to Product.
        product_type_id (int): Foreign key to ProductType.
    """

    __tablename__ = "product_product_type"

    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey("product.id"))
    product_type_id = Column(Integer, ForeignKey("product_type.id"))


class ProductLine_AttributeValue(db.Model):
    """
    Association table between product lines and attribute values (many-to-many).

    Attributes:
        id (int): Primary key.
        attribute_value_id (int): Foreign key to AttributeValue.
        product_line_id (int): Foreign key to ProductLine.
    """

    __tablename__ = "product_line_attribute_value"

    id = Column(Integer, primary_key=True)
    attribute_value_id = Column(Integer, ForeignKey("attribute_value.id"))
    product_line_id = Column(Integer, ForeignKey("product_line.id"))
