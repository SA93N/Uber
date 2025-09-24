import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.sql import func
from typing import List
import models
import schemas
import database
import auth

router = APIRouter()

@router.post("/", response_model=schemas.Order)
async def create_order(
    order: schemas.OrderCreate,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    if current_user.role not in ["employee", "admin"]:
        raise HTTPException(status_code=403, detail="Not authorized to create orders")
    
    db_order = models.Order(
        customer_id=current_user.id,
        **order.dict()
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

@router.get("/", response_model=List[schemas.Order])
async def get_orders(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    if current_user.role == "admin":
        orders = db.query(models.Order).all()
    elif current_user.role == "logistician":
        orders = db.query(models.Order).all()  # Logistician can see all orders
    else:
        orders = db.query(models.Order).filter(models.Order.customer_id == current_user.id).all()
    return orders

@router.get("/{order_id}", response_model=schemas.Order)
async def get_order(
    order_id: int,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    order = db.query(models.Order).filter(models.Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    if current_user.role not in ["admin", "logistician"] and order.customer_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to view this order")
    
    return order

@router.put("/{order_id}", response_model=schemas.Order)
async def update_order(
    order_id: int,
    order_update: schemas.OrderCreate,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    order = db.query(models.Order).filter(models.Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    if current_user.role not in ["admin", "logistician"] and order.customer_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this order")

    for key, value in order_update.dict().items():
        setattr(order, key, value)

    db.commit()
    db.refresh(order)
    return order

@router.put("/{order_id}/status", response_model=schemas.Order)
async def update_order_status(
    order_id: int,
    status_update: schemas.OrderUpdate,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    order = db.query(models.Order).filter(models.Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    if current_user.role not in ["admin", "logistician"]:
        raise HTTPException(status_code=403, detail="Not authorized to update order status")

    if status_update.status:
        order.status = status_update.status
        if status_update.status == "assigned" and status_update.assigned_vehicle_id:
            order.assigned_vehicle_id = status_update.assigned_vehicle_id
            order.vehicle_id = status_update.assigned_vehicle_id
            order.assigned_at = func.now()
        elif status_update.status == "delivered":
            order.delivered_at = func.now()

    db.commit()
    db.refresh(order)
    return order

@router.delete("/{order_id}")
async def delete_order(
    order_id: int,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    order = db.query(models.Order).filter(models.Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    if current_user.role not in ["admin"] and order.customer_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this order")
    
    db.delete(order)
    db.commit()
    return {"message": "Order deleted"}