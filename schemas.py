from pydantic import BaseModel
class RestaurantCreate(BaseModel):
    name:str
    location:str
    rating:float
    image_url:str
    
class FoodItemCreate(BaseModel):
    restaurant_id:int
    name:str
    price:float
    category:str
    image_url:str
    
class UserCreate(BaseModel):
    name:str
    email:str
    password:str
    
class CartCreate(BaseModel):
    user_id:int
    food_id:int
    quantity:int
    
class AddressCreate(BaseModel):
    user_id:int
    city:str
    area:str
    pincode:str
    
class OrderCreate(BaseModel):
    user_id:int
    address_id:int
    status:str
    payment_method: str
    
class OrderItemCreate(BaseModel):
    order_id:int
    food_id:int
    quantity:int
    price:float

class LoginRequest(BaseModel):
    email:str
    password:str
    
class PaymentCreate(BaseModel):
    order_id:int
    status:str
    
from typing import Optional   
class ChatRequest(BaseModel):
    message: str
    user_id: Optional[int] = None