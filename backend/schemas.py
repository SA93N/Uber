from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    role: str = "employee"

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

class VehicleBase(BaseModel):
    license_plate: str
    vehicle_type: str
    capacity: float
    driver_id: int
    current_location: str
    status: str = "available"

class VehicleCreate(VehicleBase):
    pass

class Vehicle(VehicleBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True

class OrderBase(BaseModel):
    pickup_location: str
    delivery_location: str
    cargo_description: str
    weight: float
    volume: float
    special_requirements: Optional[str] = None

class OrderCreate(OrderBase):
    pass

class OrderUpdate(BaseModel):
    status: Optional[str] = None
    assigned_vehicle_id: Optional[int] = None

class Order(OrderBase):
    id: int
    customer_id: int
    status: str
    vehicle_id: Optional[int]
    assigned_vehicle_id: Optional[int]
    created_at: datetime
    updated_at: Optional[datetime]
    assigned_at: Optional[datetime]
    delivered_at: Optional[datetime]

    class Config:
        orm_mode = True