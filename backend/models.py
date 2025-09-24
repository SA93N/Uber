import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Text, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import database

Base = database.Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    full_name = Column(String)
    role = Column(String, default="employee")  # employee, logistician, driver, admin
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)
    license_plate = Column(String, unique=True, index=True)
    vehicle_type = Column(String)  # truck, van, car, etc.
    capacity = Column(Float)  # in tons or cubic meters
    driver_id = Column(Integer, ForeignKey("users.id"))
    current_location = Column(String)  # GPS coordinates or address
    status = Column(String, default="available")  # available, busy, maintenance
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    driver = relationship("User")

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("users.id"))
    pickup_location = Column(String)
    delivery_location = Column(String)
    cargo_description = Column(Text)
    weight = Column(Float)
    volume = Column(Float)
    special_requirements = Column(Text)
    status = Column(String, default="pending")  # pending, assigned, in_transit, delivered, cancelled
    assigned_vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=True)
    assigned_at = Column(DateTime(timezone=True), nullable=True)
    delivered_at = Column(DateTime(timezone=True), nullable=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    customer = relationship("User")
    vehicle = relationship("Vehicle", foreign_keys=[vehicle_id])
    assigned_vehicle = relationship("Vehicle", foreign_keys=[assigned_vehicle_id])