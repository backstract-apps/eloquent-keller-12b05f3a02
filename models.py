from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Restaurants(Base):
    __tablename__ = 'restaurants'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    address = Column(String, primary_key=False )
    tax_rate = Column(Float, primary_key=False )
    currency = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    restaurant_id = Column(Integer, primary_key=False )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Shifts(Base):
    __tablename__ = 'shifts'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    restaurant_id = Column(Integer, primary_key=False )
    clock_in = Column(DateTime, primary_key=False )
    clock_out = Column(DateTime, primary_key=False )


class MenuItems(Base):
    __tablename__ = 'menu_items'
    id = Column(Integer, primary_key=True, autoincrement=True )
    restaurant_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    category = Column(String, primary_key=False )
    base_price = Column(Float, primary_key=False )
    is_available = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class InventoryItems(Base):
    __tablename__ = 'inventory_items'
    id = Column(Integer, primary_key=True, autoincrement=True )
    restaurant_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    unit_of_measure = Column(String, primary_key=False )
    current_stock = Column(Float, primary_key=False )
    reorder_point = Column(Float, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Recipes(Base):
    __tablename__ = 'recipes'
    menu_item_id = Column(Integer, primary_key=True )
    inventory_item_id = Column(Integer, primary_key=True )
    quantity_needed = Column(Float, primary_key=False )


class Customers(Base):
    __tablename__ = 'customers'
    id = Column(Integer, primary_key=True, autoincrement=True )
    restaurant_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    phone = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Orders(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True, autoincrement=True )
    restaurant_id = Column(Integer, primary_key=False )
    customer_id = Column(Integer, primary_key=False )
    order_source = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    total_amount = Column(Float, primary_key=False )
    fulfillment_type = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class OrderItems(Base):
    __tablename__ = 'order_items'
    id = Column(Integer, primary_key=True, autoincrement=True )
    order_id = Column(Integer, primary_key=False )
    menu_item_id = Column(Integer, primary_key=False )
    quantity = Column(Integer, primary_key=False )
    unit_price = Column(Float, primary_key=False )
    notes = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


