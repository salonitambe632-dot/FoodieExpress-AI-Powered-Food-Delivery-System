from sqlalchemy import Column,Integer,String,Float,ForeignKey,DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base

# User Table
class User(Base):
    __tablename__="users"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String)
    email=Column(String,unique=True)
    password=Column(String)
    created_at=Column(DateTime(timezone=True),
                      server_default=func.now())
    orders=relationship("Order",
                        back_populates="user")
    addresses=relationship(
    "Address",
    back_populates="user")
    
# Restaurant Table
class Restaurant(Base):
    __tablename__="restaurants"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String)
    location=Column(String)
    rating=Column(Float,
                  default=0)
    image_url = Column(String)
    foods=relationship("FoodItem",
                       back_populates="restaurant")
    
# Food Items
class FoodItem(Base):
    __tablename__="food_items"
    id=Column(Integer,primary_key=True,index=True)
    restaurant_id=Column(Integer,ForeignKey("restaurants.id"))
    name=Column(String)
    price=Column(Float)
    category=Column(String)
    image_url = Column(String)
    restaurant=relationship("Restaurant",
                            back_populates="foods")
    order_items=relationship(
        "OrderItem",
        back_populates="food")
    
# Cart Table
class Cart(Base):
    __tablename__="cart"
    id=Column(Integer,primary_key=True,index=True)
    user_id=Column(Integer,ForeignKey("users.id"))
    food_id=Column(Integer,ForeignKey("food_items.id"))
    quantity=Column(Integer)
    user=relationship("User")
    food=relationship("FoodItem")
    
# Address Table
class Address(Base):
    __tablename__="addresses"
    id=Column(Integer,primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    city=Column(String)
    area=Column(String)
    pincode=Column(String)
    user=relationship(
    "User",
    back_populates="addresses")
    
# Orders Table
class Order(Base):
    __tablename__="orders"
    id=Column(Integer,primary_key=True,index=True)
    user_id=Column(Integer,ForeignKey("users.id"))
    address_id = Column(Integer, ForeignKey("addresses.id"))
    total_amount=Column(Float)
    payment_method=Column(String)
    status=Column(String)
    created_at=Column(DateTime(timezone=True),
                      server_default=func.now())
    
    user=relationship("User",
                      back_populates="orders")
    items=relationship("OrderItem",
                       back_populates="order")
    payment=relationship(
    "Payment",
    back_populates="order",
    uselist=False)
    
# Order Items Table
class OrderItem(Base):
    __tablename__="order_items"
    id=Column(Integer,primary_key=True,index=True)
    order_id=Column(Integer,ForeignKey("orders.id"))
    food_id=Column(Integer,ForeignKey("food_items.id"))
    quantity=Column(Integer)
    price=Column(Float)
    order=relationship("Order",
                       back_populates="items")
    food=relationship(
        "FoodItem",
        back_populates="order_items")
    
    
# Payments Table
class Payment(Base):
    __tablename__="payments"
    id=Column(Integer,primary_key=True,index=True)
    order_id=Column(Integer,ForeignKey("orders.id"))
    amount=Column(Float)
    status=Column(String,
                  default="Paid")
    created_at=Column(DateTime(timezone=True),
                      server_default=func.now())
    order=relationship("Order")

    