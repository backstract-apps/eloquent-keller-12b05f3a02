from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def post_customers(db: Session, raw_data: schemas.PostCustomers):
    restaurant_id: int = raw_data.restaurant_id
    name: str = raw_data.name
    phone: str = raw_data.phone
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "phone": phone,
        "created_at": created_at,
        "restaurant_id": restaurant_id,
    }
    new_customers = models.Customers(**record_to_be_added)
    db.add(new_customers)
    db.commit()
    db.refresh(new_customers)
    customers_inserted_record = new_customers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_inserted_record": customers_inserted_record},
    }
    return res


async def delete_customers_id(db: Session, id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customers_deleted = record_to_delete.to_dict()
    else:
        customers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_deleted": customers_deleted},
    }
    return res


async def get_inventory_items_id(db: Session, id: int):

    query = db.query(models.InventoryItems)
    query = query.filter(and_(models.InventoryItems.id == id))

    inventory_items_one = query.first()

    inventory_items_one = (
        (
            inventory_items_one.to_dict()
            if hasattr(inventory_items_one, "to_dict")
            else vars(inventory_items_one)
        )
        if inventory_items_one
        else inventory_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_items_one": inventory_items_one},
    }
    return res


async def post_inventory_items(db: Session, raw_data: schemas.PostInventoryItems):
    restaurant_id: int = raw_data.restaurant_id
    name: str = raw_data.name
    unit_of_measure: str = raw_data.unit_of_measure
    current_stock: float = raw_data.current_stock
    reorder_point: float = raw_data.reorder_point
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "current_stock": current_stock,
        "reorder_point": reorder_point,
        "restaurant_id": restaurant_id,
        "unit_of_measure": unit_of_measure,
    }
    new_inventory_items = models.InventoryItems(**record_to_be_added)
    db.add(new_inventory_items)
    db.commit()
    db.refresh(new_inventory_items)
    inventory_items_inserted_record = new_inventory_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_items_inserted_record": inventory_items_inserted_record},
    }
    return res


async def put_inventory_items_id(db: Session, raw_data: schemas.PutInventoryItemsId):
    id: int = raw_data.id
    restaurant_id: int = raw_data.restaurant_id
    name: str = raw_data.name
    unit_of_measure: str = raw_data.unit_of_measure
    current_stock: float = raw_data.current_stock
    reorder_point: float = raw_data.reorder_point
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.InventoryItems)
    query = query.filter(and_(models.InventoryItems.id == id))
    inventory_items_edited_record = query.first()

    if inventory_items_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "current_stock": current_stock,
            "reorder_point": reorder_point,
            "restaurant_id": restaurant_id,
            "unit_of_measure": unit_of_measure,
        }.items():
            setattr(inventory_items_edited_record, key, value)

        db.commit()
        db.refresh(inventory_items_edited_record)

        inventory_items_edited_record = (
            inventory_items_edited_record.to_dict()
            if hasattr(inventory_items_edited_record, "to_dict")
            else vars(inventory_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_items_edited_record": inventory_items_edited_record},
    }
    return res


async def delete_inventory_items_id(db: Session, id: int):

    query = db.query(models.InventoryItems)
    query = query.filter(and_(models.InventoryItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        inventory_items_deleted = record_to_delete.to_dict()
    else:
        inventory_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_items_deleted": inventory_items_deleted},
    }
    return res


async def get_orders_id(db: Session, id: int):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    orders_one = query.first()

    orders_one = (
        (orders_one.to_dict() if hasattr(orders_one, "to_dict") else vars(orders_one))
        if orders_one
        else orders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_one": orders_one},
    }
    return res


async def post_orders(db: Session, raw_data: schemas.PostOrders):
    restaurant_id: int = raw_data.restaurant_id
    customer_id: int = raw_data.customer_id
    order_source: str = raw_data.order_source
    status: str = raw_data.status
    total_amount: float = raw_data.total_amount
    fulfillment_type: str = raw_data.fulfillment_type
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "created_at": created_at,
        "customer_id": customer_id,
        "order_source": order_source,
        "total_amount": total_amount,
        "restaurant_id": restaurant_id,
        "fulfillment_type": fulfillment_type,
    }
    new_orders = models.Orders(**record_to_be_added)
    db.add(new_orders)
    db.commit()
    db.refresh(new_orders)
    orders_inserted_record = new_orders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_inserted_record": orders_inserted_record},
    }
    return res


async def put_orders_id(db: Session, raw_data: schemas.PutOrdersId):
    id: int = raw_data.id
    restaurant_id: int = raw_data.restaurant_id
    customer_id: int = raw_data.customer_id
    order_source: str = raw_data.order_source
    status: str = raw_data.status
    total_amount: float = raw_data.total_amount
    fulfillment_type: str = raw_data.fulfillment_type
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))
    orders_edited_record = query.first()

    if orders_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "created_at": created_at,
            "customer_id": customer_id,
            "order_source": order_source,
            "total_amount": total_amount,
            "restaurant_id": restaurant_id,
            "fulfillment_type": fulfillment_type,
        }.items():
            setattr(orders_edited_record, key, value)

        db.commit()
        db.refresh(orders_edited_record)

        orders_edited_record = (
            orders_edited_record.to_dict()
            if hasattr(orders_edited_record, "to_dict")
            else vars(orders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_edited_record": orders_edited_record},
    }
    return res


async def delete_orders_id(db: Session, id: int):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        orders_deleted = record_to_delete.to_dict()
    else:
        orders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_deleted": orders_deleted},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    restaurant_id: int = raw_data.restaurant_id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "is_active": is_active,
        "created_at": created_at,
        "password_hash": password_hash,
        "restaurant_id": restaurant_id,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    restaurant_id: int = raw_data.restaurant_id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "is_active": is_active,
            "created_at": created_at,
            "password_hash": password_hash,
            "restaurant_id": restaurant_id,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_menu_items_id(db: Session, id: int):

    query = db.query(models.MenuItems)
    query = query.filter(and_(models.MenuItems.id == id))

    menu_items_one = query.first()

    menu_items_one = (
        (
            menu_items_one.to_dict()
            if hasattr(menu_items_one, "to_dict")
            else vars(menu_items_one)
        )
        if menu_items_one
        else menu_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menu_items_one": menu_items_one},
    }
    return res


async def post_menu_items(db: Session, raw_data: schemas.PostMenuItems):
    restaurant_id: int = raw_data.restaurant_id
    name: str = raw_data.name
    category: str = raw_data.category
    base_price: float = raw_data.base_price
    is_available: int = raw_data.is_available
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "category": category,
        "base_price": base_price,
        "created_at": created_at,
        "is_available": is_available,
        "restaurant_id": restaurant_id,
    }
    new_menu_items = models.MenuItems(**record_to_be_added)
    db.add(new_menu_items)
    db.commit()
    db.refresh(new_menu_items)
    menu_items_inserted_record = new_menu_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menu_items_inserted_record": menu_items_inserted_record},
    }
    return res


async def put_menu_items_id(db: Session, raw_data: schemas.PutMenuItemsId):
    id: int = raw_data.id
    restaurant_id: int = raw_data.restaurant_id
    name: str = raw_data.name
    category: str = raw_data.category
    base_price: float = raw_data.base_price
    is_available: int = raw_data.is_available
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.MenuItems)
    query = query.filter(and_(models.MenuItems.id == id))
    menu_items_edited_record = query.first()

    if menu_items_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "category": category,
            "base_price": base_price,
            "created_at": created_at,
            "is_available": is_available,
            "restaurant_id": restaurant_id,
        }.items():
            setattr(menu_items_edited_record, key, value)

        db.commit()
        db.refresh(menu_items_edited_record)

        menu_items_edited_record = (
            menu_items_edited_record.to_dict()
            if hasattr(menu_items_edited_record, "to_dict")
            else vars(menu_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menu_items_edited_record": menu_items_edited_record},
    }
    return res


async def delete_menu_items_id(db: Session, id: int):

    query = db.query(models.MenuItems)
    query = query.filter(and_(models.MenuItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        menu_items_deleted = record_to_delete.to_dict()
    else:
        menu_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menu_items_deleted": menu_items_deleted},
    }
    return res


async def post_recipes(db: Session, raw_data: schemas.PostRecipes):
    menu_item_id: int = raw_data.menu_item_id
    inventory_item_id: int = raw_data.inventory_item_id
    quantity_needed: float = raw_data.quantity_needed

    record_to_be_added = {
        "menu_item_id": menu_item_id,
        "quantity_needed": quantity_needed,
        "inventory_item_id": inventory_item_id,
    }
    new_recipes = models.Recipes(**record_to_be_added)
    db.add(new_recipes)
    db.commit()
    db.refresh(new_recipes)
    recipes_inserted_record = new_recipes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_inserted_record": recipes_inserted_record},
    }
    return res


async def delete_recipes_menu_item_id(db: Session, menu_item_id: int):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.menu_item_id == menu_item_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipes_deleted = record_to_delete.to_dict()
    else:
        recipes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_deleted": recipes_deleted},
    }
    return res


async def post_shifts(db: Session, raw_data: schemas.PostShifts):
    user_id: int = raw_data.user_id
    restaurant_id: int = raw_data.restaurant_id
    clock_in: str = raw_data.clock_in
    clock_out: str = raw_data.clock_out

    record_to_be_added = {
        "user_id": user_id,
        "clock_in": clock_in,
        "clock_out": clock_out,
        "restaurant_id": restaurant_id,
    }
    new_shifts = models.Shifts(**record_to_be_added)
    db.add(new_shifts)
    db.commit()
    db.refresh(new_shifts)
    shifts_inserted_record = new_shifts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shifts_inserted_record": shifts_inserted_record},
    }
    return res


async def delete_shifts_id(db: Session, id: int):

    query = db.query(models.Shifts)
    query = query.filter(and_(models.Shifts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        shifts_deleted = record_to_delete.to_dict()
    else:
        shifts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shifts_deleted": shifts_deleted},
    }
    return res


async def get_restaurants_id(db: Session, id: int):

    query = db.query(models.Restaurants)
    query = query.filter(and_(models.Restaurants.id == id))

    restaurants_one = query.first()

    restaurants_one = (
        (
            restaurants_one.to_dict()
            if hasattr(restaurants_one, "to_dict")
            else vars(restaurants_one)
        )
        if restaurants_one
        else restaurants_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_one": restaurants_one},
    }
    return res


async def post_restaurants(db: Session, raw_data: schemas.PostRestaurants):
    name: str = raw_data.name
    address: str = raw_data.address
    tax_rate: float = raw_data.tax_rate
    currency: str = raw_data.currency
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "address": address,
        "currency": currency,
        "tax_rate": tax_rate,
        "created_at": created_at,
    }
    new_restaurants = models.Restaurants(**record_to_be_added)
    db.add(new_restaurants)
    db.commit()
    db.refresh(new_restaurants)
    restaurants_inserted_record = new_restaurants.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_inserted_record": restaurants_inserted_record},
    }
    return res


async def put_restaurants_id(db: Session, raw_data: schemas.PutRestaurantsId):
    id: int = raw_data.id
    name: str = raw_data.name
    address: str = raw_data.address
    tax_rate: float = raw_data.tax_rate
    currency: str = raw_data.currency
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Restaurants)
    query = query.filter(and_(models.Restaurants.id == id))
    restaurants_edited_record = query.first()

    if restaurants_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "address": address,
            "currency": currency,
            "tax_rate": tax_rate,
            "created_at": created_at,
        }.items():
            setattr(restaurants_edited_record, key, value)

        db.commit()
        db.refresh(restaurants_edited_record)

        restaurants_edited_record = (
            restaurants_edited_record.to_dict()
            if hasattr(restaurants_edited_record, "to_dict")
            else vars(restaurants_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_edited_record": restaurants_edited_record},
    }
    return res


async def delete_restaurants_id(db: Session, id: int):

    query = db.query(models.Restaurants)
    query = query.filter(and_(models.Restaurants.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        restaurants_deleted = record_to_delete.to_dict()
    else:
        restaurants_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_deleted": restaurants_deleted},
    }
    return res


async def get_order_items_id(db: Session, id: int):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))

    order_items_one = query.first()

    order_items_one = (
        (
            order_items_one.to_dict()
            if hasattr(order_items_one, "to_dict")
            else vars(order_items_one)
        )
        if order_items_one
        else order_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_one": order_items_one},
    }
    return res


async def post_order_items(db: Session, raw_data: schemas.PostOrderItems):
    order_id: int = raw_data.order_id
    menu_item_id: int = raw_data.menu_item_id
    quantity: int = raw_data.quantity
    unit_price: float = raw_data.unit_price
    notes: str = raw_data.notes
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "notes": notes,
        "order_id": order_id,
        "quantity": quantity,
        "created_at": created_at,
        "unit_price": unit_price,
        "menu_item_id": menu_item_id,
    }
    new_order_items = models.OrderItems(**record_to_be_added)
    db.add(new_order_items)
    db.commit()
    db.refresh(new_order_items)
    order_items_inserted_record = new_order_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_inserted_record": order_items_inserted_record},
    }
    return res


async def put_order_items_id(db: Session, raw_data: schemas.PutOrderItemsId):
    id: int = raw_data.id
    order_id: int = raw_data.order_id
    menu_item_id: int = raw_data.menu_item_id
    quantity: int = raw_data.quantity
    unit_price: float = raw_data.unit_price
    notes: str = raw_data.notes
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))
    order_items_edited_record = query.first()

    if order_items_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "order_id": order_id,
            "quantity": quantity,
            "created_at": created_at,
            "unit_price": unit_price,
            "menu_item_id": menu_item_id,
        }.items():
            setattr(order_items_edited_record, key, value)

        db.commit()
        db.refresh(order_items_edited_record)

        order_items_edited_record = (
            order_items_edited_record.to_dict()
            if hasattr(order_items_edited_record, "to_dict")
            else vars(order_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_edited_record": order_items_edited_record},
    }
    return res


async def delete_order_items_id(db: Session, id: int):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        order_items_deleted = record_to_delete.to_dict()
    else:
        order_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_deleted": order_items_deleted},
    }
    return res


async def get_customers(db: Session):

    query = db.query(models.Customers)

    customers_all = query.all()
    customers_all = (
        [new_data.to_dict() for new_data in customers_all]
        if customers_all
        else customers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_all": customers_all},
    }
    return res


async def get_customers_id(db: Session, id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.id == id))

    customers_one = query.first()

    customers_one = (
        (
            customers_one.to_dict()
            if hasattr(customers_one, "to_dict")
            else vars(customers_one)
        )
        if customers_one
        else customers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_one": customers_one},
    }
    return res


async def get_inventory_items(db: Session):

    query = db.query(models.InventoryItems)

    inventory_items_all = query.all()
    inventory_items_all = (
        [new_data.to_dict() for new_data in inventory_items_all]
        if inventory_items_all
        else inventory_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_items_all": inventory_items_all},
    }
    return res


async def put_recipes_menu_item_id(db: Session, raw_data: schemas.PutRecipesMenuItemId):
    menu_item_id: int = raw_data.menu_item_id
    inventory_item_id: int = raw_data.inventory_item_id
    quantity_needed: float = raw_data.quantity_needed

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.menu_item_id == menu_item_id))
    recipes_edited_record = query.first()

    if recipes_edited_record:
        for key, value in {
            "menu_item_id": menu_item_id,
            "quantity_needed": quantity_needed,
            "inventory_item_id": inventory_item_id,
        }.items():
            setattr(recipes_edited_record, key, value)

        db.commit()
        db.refresh(recipes_edited_record)

        recipes_edited_record = (
            recipes_edited_record.to_dict()
            if hasattr(recipes_edited_record, "to_dict")
            else vars(recipes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_edited_record": recipes_edited_record},
    }
    return res


async def get_recipes(db: Session):

    query = db.query(models.Recipes)

    recipes_all = query.all()
    recipes_all = (
        [new_data.to_dict() for new_data in recipes_all] if recipes_all else recipes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_all": recipes_all},
    }
    return res


async def get_recipes_menu_item_id(db: Session, menu_item_id: int):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.menu_item_id == menu_item_id))

    recipes_one = query.first()

    recipes_one = (
        (
            recipes_one.to_dict()
            if hasattr(recipes_one, "to_dict")
            else vars(recipes_one)
        )
        if recipes_one
        else recipes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_one": recipes_one},
    }
    return res


async def put_customers_id(db: Session, raw_data: schemas.PutCustomersId):
    id: int = raw_data.id
    restaurant_id: int = raw_data.restaurant_id
    name: str = raw_data.name
    phone: str = raw_data.phone
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.id == id))
    customers_edited_record = query.first()

    if customers_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "phone": phone,
            "created_at": created_at,
            "restaurant_id": restaurant_id,
        }.items():
            setattr(customers_edited_record, key, value)

        db.commit()
        db.refresh(customers_edited_record)

        customers_edited_record = (
            customers_edited_record.to_dict()
            if hasattr(customers_edited_record, "to_dict")
            else vars(customers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_edited_record": customers_edited_record},
    }
    return res


async def get_orders(db: Session):

    query = db.query(models.Orders)

    orders_all = query.all()
    orders_all = (
        [new_data.to_dict() for new_data in orders_all] if orders_all else orders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_all": orders_all},
    }
    return res


async def get_shifts(db: Session):

    query = db.query(models.Shifts)

    shifts_all = query.all()
    shifts_all = (
        [new_data.to_dict() for new_data in shifts_all] if shifts_all else shifts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shifts_all": shifts_all},
    }
    return res


async def get_shifts_id(db: Session, id: int):

    query = db.query(models.Shifts)
    query = query.filter(and_(models.Shifts.id == id))

    shifts_one = query.first()

    shifts_one = (
        (shifts_one.to_dict() if hasattr(shifts_one, "to_dict") else vars(shifts_one))
        if shifts_one
        else shifts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shifts_one": shifts_one},
    }
    return res


async def put_shifts_id(db: Session, raw_data: schemas.PutShiftsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    restaurant_id: int = raw_data.restaurant_id
    clock_in: str = raw_data.clock_in
    clock_out: str = raw_data.clock_out

    query = db.query(models.Shifts)
    query = query.filter(and_(models.Shifts.id == id))
    shifts_edited_record = query.first()

    if shifts_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "clock_in": clock_in,
            "clock_out": clock_out,
            "restaurant_id": restaurant_id,
        }.items():
            setattr(shifts_edited_record, key, value)

        db.commit()
        db.refresh(shifts_edited_record)

        shifts_edited_record = (
            shifts_edited_record.to_dict()
            if hasattr(shifts_edited_record, "to_dict")
            else vars(shifts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shifts_edited_record": shifts_edited_record},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_order_items(db: Session):

    query = db.query(models.OrderItems)

    order_items_all = query.all()
    order_items_all = (
        [new_data.to_dict() for new_data in order_items_all]
        if order_items_all
        else order_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_all": order_items_all},
    }
    return res


async def get_menu_items(db: Session):

    query = db.query(models.MenuItems)

    menu_items_all = query.all()
    menu_items_all = (
        [new_data.to_dict() for new_data in menu_items_all]
        if menu_items_all
        else menu_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menu_items_all": menu_items_all},
    }
    return res


async def get_restaurants(db: Session):

    query = db.query(models.Restaurants)

    restaurants_all = query.all()
    restaurants_all = (
        [new_data.to_dict() for new_data in restaurants_all]
        if restaurants_all
        else restaurants_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_all": restaurants_all},
    }
    return res
