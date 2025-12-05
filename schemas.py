from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Restaurants(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    tax_rate: Optional[float]=None
    currency: Optional[str]=None
    created_at: Optional[Any]=None


class ReadRestaurants(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    tax_rate: Optional[float]=None
    currency: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    restaurant_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    restaurant_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Shifts(BaseModel):
    user_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    clock_in: Optional[Any]=None
    clock_out: Optional[Any]=None


class ReadShifts(BaseModel):
    user_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    clock_in: Optional[Any]=None
    clock_out: Optional[Any]=None
    class Config:
        from_attributes = True


class MenuItems(BaseModel):
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    category: Optional[str]=None
    base_price: Optional[float]=None
    is_available: Optional[int]=None
    created_at: Optional[Any]=None


class ReadMenuItems(BaseModel):
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    category: Optional[str]=None
    base_price: Optional[float]=None
    is_available: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class InventoryItems(BaseModel):
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    unit_of_measure: Optional[str]=None
    current_stock: Optional[float]=None
    reorder_point: Optional[float]=None
    created_at: Optional[Any]=None


class ReadInventoryItems(BaseModel):
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    unit_of_measure: Optional[str]=None
    current_stock: Optional[float]=None
    reorder_point: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    menu_item_id: int
    inventory_item_id: int
    quantity_needed: Optional[float]=None


class ReadRecipes(BaseModel):
    menu_item_id: int
    inventory_item_id: int
    quantity_needed: Optional[float]=None
    class Config:
        from_attributes = True


class Customers(BaseModel):
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[Any]=None


class ReadCustomers(BaseModel):
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    restaurant_id: Optional[int]=None
    customer_id: Optional[int]=None
    order_source: Optional[str]=None
    status: Optional[str]=None
    total_amount: Optional[float]=None
    fulfillment_type: Optional[str]=None
    created_at: Optional[Any]=None


class ReadOrders(BaseModel):
    restaurant_id: Optional[int]=None
    customer_id: Optional[int]=None
    order_source: Optional[str]=None
    status: Optional[str]=None
    total_amount: Optional[float]=None
    fulfillment_type: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class OrderItems(BaseModel):
    order_id: Optional[int]=None
    menu_item_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price: Optional[float]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None


class ReadOrderItems(BaseModel):
    order_id: Optional[int]=None
    menu_item_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price: Optional[float]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostCustomers(BaseModel):
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostInventoryItems(BaseModel):
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    unit_of_measure: Optional[str]=None
    current_stock: Optional[Any]=None
    reorder_point: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutInventoryItemsId(BaseModel):
    id: int = Field(...)
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    unit_of_measure: Optional[str]=None
    current_stock: Optional[Any]=None
    reorder_point: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    restaurant_id: Optional[int]=None
    customer_id: Optional[int]=None
    order_source: Optional[str]=None
    status: Optional[str]=None
    total_amount: Optional[Any]=None
    fulfillment_type: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: int = Field(...)
    restaurant_id: Optional[int]=None
    customer_id: Optional[int]=None
    order_source: Optional[str]=None
    status: Optional[str]=None
    total_amount: Optional[Any]=None
    fulfillment_type: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    restaurant_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    restaurant_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostMenuItems(BaseModel):
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    category: Optional[str]=None
    base_price: Optional[Any]=None
    is_available: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutMenuItemsId(BaseModel):
    id: int = Field(...)
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    category: Optional[str]=None
    base_price: Optional[Any]=None
    is_available: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    menu_item_id: int = Field(...)
    inventory_item_id: int = Field(...)
    quantity_needed: Optional[Any]=None

    class Config:
        from_attributes = True



class PostShifts(BaseModel):
    user_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    clock_in: Optional[str]=None
    clock_out: Optional[str]=None

    class Config:
        from_attributes = True



class PostRestaurants(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    tax_rate: Optional[Any]=None
    currency: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRestaurantsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    address: Optional[str]=None
    tax_rate: Optional[Any]=None
    currency: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrderItems(BaseModel):
    order_id: Optional[int]=None
    menu_item_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price: Optional[Any]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrderItemsId(BaseModel):
    id: int = Field(...)
    order_id: Optional[int]=None
    menu_item_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price: Optional[Any]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipesMenuItemId(BaseModel):
    menu_item_id: int = Field(...)
    inventory_item_id: int = Field(...)
    quantity_needed: Optional[Any]=None

    class Config:
        from_attributes = True



class PutCustomersId(BaseModel):
    id: int = Field(...)
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutShiftsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    clock_in: Optional[str]=None
    clock_out: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteCustomersIdQueryParams(BaseModel):
    """Query parameter validation for delete_customers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInventoryItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_inventory_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInventoryItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_inventory_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMenuItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_menu_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMenuItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_menu_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesMenuItemIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_menu_item_id"""
    menu_item_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteShiftsIdQueryParams(BaseModel):
    """Query parameter validation for delete_shifts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRestaurantsIdQueryParams(BaseModel):
    """Query parameter validation for get_restaurants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRestaurantsIdQueryParams(BaseModel):
    """Query parameter validation for delete_restaurants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCustomersIdQueryParams(BaseModel):
    """Query parameter validation for get_customers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesMenuItemIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_menu_item_id"""
    menu_item_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetShiftsIdQueryParams(BaseModel):
    """Query parameter validation for get_shifts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
