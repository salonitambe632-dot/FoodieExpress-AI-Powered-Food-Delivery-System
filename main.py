from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session
from database import get_db
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import func
from sqlalchemy import text
import os
from dotenv import load_dotenv
from groq import Groq
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Restaurant database
from model import Restaurant
from schemas import RestaurantCreate
@app.get("/")
def home():
    return{"message":"Welcome to Food Delivery API"}

@app.get("/restaurants")
def get_restaurants(db:Session=Depends(get_db)):
    return db.query(Restaurant).all()

@app.get("/restaurants/{restaurant_id}")
def get_restaurant(
    restaurant_id:int,
    db:Session=Depends(get_db)):
    restaurant=db.query(Restaurant).filter(
        Restaurant.id==restaurant_id).first()
    return restaurant

@app.get("/restaurants/{restaurant_id}/food")
def get_restaurant_foods(restaurant_id:int,
                         db:Session=Depends(get_db)):
    foods=db.query(FoodItem).filter(
        FoodItem.restaurant_id==restaurant_id).all()
    if not foods:
        return{"error":"Food not found for this Restaurant"}
    return foods

@app.get("/restaurants/search/{name}")
def search_restaurant(name:str,
                      db:Session=Depends(get_db)):
    restaurants=db.query(Restaurant).filter(
        Restaurant.name.ilike(f"%{name}%")).all()
    if not restaurants:
        return{"error":"Restaurant Not Found"}
    return restaurants

@app.post("/insert_restaurants")
def insert_restaurants(db: Session = Depends(get_db)):

    restaurants = [

        Restaurant(name="Pizza Palace", location="Pune", rating=4.6, image_url=""),

        Restaurant(name="Burger Hub", location="Pune", rating=4.5, image_url=""),

        Restaurant(name="Biryani House", location="Pune", rating=4.7, image_url=""),

        Restaurant(name="South Spice", location="Pune", rating=4.4, image_url=""),

        Restaurant(name="Chinese Wok", location="Pune", rating=4.5, image_url=""),

        Restaurant(name="Cafe Delight", location="Pune", rating=4.6, image_url=""),

        Restaurant(name="Sweet Treats", location="Pune", rating=4.8, image_url="")
    ]

    db.add_all(restaurants)
    db.commit()

    return {
        "message": "Restaurants Inserted Successfully"
    }
    
@app.put("/update_restaurants")
def update_restaurants(db: Session = Depends(get_db)):

    updates = {
        "Pizza Palace": "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=1200",
        "Burger Hub": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=1200",
        "Biryani House": "https://www.firstbite.ae/wp-content/uploads/2025/02/Best-Biryani-Restaurant.webp",
        "South Spice": "https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=1200",
        "Chinese Wok": "https://images.unsplash.com/photo-1563245372-f21724e3856d?w=1200",
        "Cafe Delight": "https://images.unsplash.com/photo-1509042239860-f550ce710b93?w=1200",
        "Sweet Treats": "https://images.unsplash.com/photo-1563729784474-d77dbb933a9e?w=1200"
    }

    for name, image in updates.items():

        restaurant = (
            db.query(Restaurant)
            .filter(Restaurant.name == name)
            .first()
        )

        if restaurant:
            restaurant.image_url = image

    db.commit()

    return {
        "message": "✅ All restaurant images updated successfully."
    }

@app.put("/restaurants/{restaurant_id}")
def update_restaurant(
    restaurant_id:int,
    restaurant:RestaurantCreate,
    db:Session=Depends(get_db)):
    db_restaurant=db.query(Restaurant).filter(
        Restaurant.id==restaurant_id).first()
    if db_restaurant is None:
        return{"error":"Restaurant not found"}
    db_restaurant.name=restaurant.name
    db_restaurant.location=restaurant.location
    db_restaurant.rating=restaurant.rating
    db_restaurant.image_url=restaurant.image_url
    db.commit()
    return db_restaurant

@app.delete("/restaurants/{restaurant_id}")
def delete_restaurant(
    restaurant_id:int,
    db:Session=Depends(get_db)):
    restaurant=db.query(Restaurant).filter(
        Restaurant.id==restaurant_id).first()
    if restaurant is None:
        return{"error":"Restaurant not found"}
    db.delete(restaurant)
    db.commit()
    return restaurant

@app.post("/restaurants")
def create_restaurant(restaurant:RestaurantCreate,db:Session=Depends(get_db)):
    new_restaurant=Restaurant(name=restaurant.name,
                              location=restaurant.location,
                              rating=restaurant.rating,
                              image_url=restaurant.image_url)
    
    db.add(new_restaurant)
    db.commit()
    db.refresh(new_restaurant)
    return new_restaurant

# Food Database

from model import FoodItem
from schemas import FoodItemCreate

@app.post("/food")
def create_food(food:FoodItemCreate,
                db:Session=Depends(get_db)):
    new_food=FoodItem(restaurant_id=food.restaurant_id,
                      name=food.name,
                      price=food.price,
                      category=food.category,
                      image_url=food.image_url)
    db.add(new_food)
    db.commit()
    db.refresh(new_food)
    return new_food

@app.post("/insert_foods")
def insert_foods(db: Session = Depends(get_db)):

    foods = [
        
        # ---------------- Street Food / Junk Food ----------------

        FoodItem(restaurant_id=11,name="Vada Pav",price=40,category="Junk Food",image_url="https://png.pngtree.com/png-clipart/20250221/original/pngtree-vada-pav-popular-indian-street-food-png-image_20488581.png"),
        FoodItem(restaurant_id=5,name="Cheese Vada Pav",price=70,category="Junk Food",image_url="https://tse3.mm.bing.net/th/id/OIP._FGCzdqh6STWcINKmHd0lwHaEK?r=0&rs=1&pid=ImgDetMain&o=7&rm=3"),
        FoodItem(restaurant_id=11,name="Dabeli",price=60,category="Junk Food",image_url="https://i0.wp.com/www.cookingfromheart.com/wp-content/uploads/2017/06/Kutchi-Dabeli-4.jpg?resize=1024%2C683"),
        FoodItem(restaurant_id=4,name="Pani Puri",price=50,category="Junk Food",image_url="https://i.pinimg.com/originals/d1/9d/15/d19d15da9b18a26d97e0b128b499f7f7.jpg?nii=t"),
        FoodItem(restaurant_id=11,name="Sev Puri",price=60,category="Junk Food",image_url="https://i.pinimg.com/originals/d1/9d/15/d19d15da9b18a26d97e0b128b499f7f7.jpg?nii=t"),
        FoodItem(restaurant_id=5,name="Bhel Puri",price=70,category="Junk Food",image_url="https://i2.wp.com/vegecravings.com/wp-content/uploads/2018/06/Bhel-Puri-Recipe-Step-By-Step-Instructions.jpg?fit=1972%2C1874&ssl=1"),
        FoodItem(restaurant_id=4,name="Dahi Puri",price=80,category="Junk Food",image_url="https://tse4.mm.bing.net/th/id/OIP.aNo-SQSWFqbDaRzaj3DfCQAAAA?r=0&rs=1&pid=ImgDetMain&o=7&rm=3"),
        FoodItem(restaurant_id=11,name="Samosa",price=30,category="Junk Food",image_url="https://i.pinimg.com/originals/64/16/73/6416733eeda35bf65bfa757d6d4c39c0.jpg"),
        FoodItem(restaurant_id=3,name="Kachori",price=40,category="Junk Food",image_url="https://img.magnific.com/premium-photo/kachori-famous-midday-snack-india-served-rustic-wooden-background-selective-focus_726363-829.jpg"),
        FoodItem(restaurant_id=11,name="Pav Bhaji",price=140,category="Junk Food",image_url="https://www.cubesnjuliennes.com/wp-content/uploads/2020/07/Instant-Pot-Mumbai-Pav-Bhaji-Recipe.jpg"),

        # ---------------- Restaurant 3 : Pizza Palace ----------------

        FoodItem(restaurant_id=3,name="Margherita zee Pizza",price=250,category="Italian",image_url="https://images.unsplash.com/photo-1513104890138-7c749659a591?w=1200"),
        FoodItem(restaurant_id=3,name="Farmhouse Pizza",price=320,category="Italian",image_url="https://tse4.mm.bing.net/th/id/OIP.Lopj0PsjY37Jz6PQtOAWDwHaFj?r=0&rs=1&pid=ImgDetMain&o=7&rm=3"),
        FoodItem(restaurant_id=3,name="Veggie Supreme Pizza",price=350,category="Italian",image_url="https://images.unsplash.com/photo-1513104890138-7c749659a591?w=1200"),
        FoodItem(restaurant_id=3,name="Cheese 4 Burst Pizza",price=390,category="Italian",image_url="https://images.unsplash.com/photo-1513104890138-7c749659a591?w=1200"),
        FoodItem(restaurant_id=3,name="Paneer Pizza",price=300,category="Italian",image_url="https://images.unsplash.com/photo-1513104890138-7c749659a591?w=1200"),

        # ---------------- Restaurant 4 : Burger Hub ----------------

        FoodItem(restaurant_id=4,name="Cheese Toast Burger",price=180,category="Fast Food",image_url="https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=1200"),
        FoodItem(restaurant_id=4,name="Chicken tasty Burger",price=220,category="Fast Food",image_url="https://tse2.mm.bing.net/th/id/OIP.2YhWR1pjiHB-qnJ0q93e1gHaGC?r=0&rs=1&pid=ImgDetMain&o=7&rm=3"),
        FoodItem(restaurant_id=4,name="Veg Delicious Burger",price=160,category="Fast Food",image_url="https://i.pinimg.com/originals/da/3c/26/da3c260780e56f28d2c5427ac954fe49.jpg"),
        FoodItem(restaurant_id=4,name="Double Patty Burger",price=260,category="Fast Food",image_url="https://tse2.mm.bing.net/th/id/OIP.WWrEwq7-WknaLPD0HTevmAAAAA?r=0&rs=1&pid=ImgDetMain&o=7&rm=3"),
        FoodItem(restaurant_id=4,name="Mexican Burger",price=240,category="Fast Food",image_url="https://tse4.mm.bing.net/th/id/OIP.5MvUDwOCC6eLS-waG_R-_wHaEH?r=0&rs=1&pid=ImgDetMain&o=7&rm=3"),

        # ---------------- Restaurant 5 : Biryani House ----------------

        FoodItem(restaurant_id=5,name="Chicken Dum Biryani",price=320,category="Indian",image_url="https://images.unsplash.com/photo-1589302168068-964664d93dc0?w=1200"),
        FoodItem(restaurant_id=5,name="Mutton Biryani",price=420,category="Indian",image_url="https://tse1.mm.bing.net/th/id/OIP.MUgHlUP9l9EW2BlwZB_LqwHaHa?r=0&rs=1&pid=ImgDetMain&o=7&rm=3"),
        FoodItem(restaurant_id=5,name="Veg1 Biryani",price=220,category="Veg Indian",image_url="https://www.indianhealthyrecipes.com/wp-content/uploads/2019/04/veg-biryani-recipe.jpg"),
        FoodItem(restaurant_id=5,name="Paneer Dum Biryani",price=260,category="Veg Indian",image_url="https://images.unsplash.com/photo-1589302168068-964664d93dc0?w=1200"),
        FoodItem(restaurant_id=5,name="Hyderabadi Biryani",price=350,category="Indian",image_url="https://tse3.mm.bing.net/th/id/OIP.Y4zVtUTsPmzPSnD32uANPgHaFj?r=0&rs=1&pid=ImgDetMain&o=7&rm=3"),

        # ---------------- Restaurant 7 : South Spice ----------------

        FoodItem(restaurant_id=7,name="Masala Dosa",price=120,category="South Indian",image_url="https://i.pinimg.com/736x/2a/c1/51/2ac15169850a766390adcba3a6d28eef.jpg"),
        FoodItem(restaurant_id=7,name="Plain Dosa",price=90,category="South Indian",image_url="https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=1200"),
        FoodItem(restaurant_id=7,name="Idli",price=70,category="South Indian",image_url="https://img.magnific.com/premium-photo/idly-sambar-idli-with-sambhar-green-red-chutney-popular-south-indian-breakfast_999766-2571.jpg"),
        FoodItem(restaurant_id=7,name="udid Vada",price=80,category="South Indian",image_url="https://i.pinimg.com/736x/aa/d3/56/aad356e1a6690ee031c318c21d4ec29d.jpg"),
        FoodItem(restaurant_id=7,name="Uttapam",price=140,category="South Indian",image_url="https://i.ndtvimg.com/i/2017-10/uttapam-recipes_806x605_81507637803.jpg"),

        # ---------------- Restaurant 8 : Chinese Wok ----------------

        FoodItem(restaurant_id=8,name="Hakka Noodles",price=180,category="Chinese",image_url="https://www.whiskaffair.com/wp-content/uploads/2020/03/Hakka-Noodles-2-3.jpg"),
        FoodItem(restaurant_id=8,name="Schezwan Noodles",price=220,category="Chinese",image_url="https://www.cookwithmanali.com/wp-content/uploads/2021/08/Schezwan-Noodles-676x1024.jpg"),
        FoodItem(restaurant_id=8,name="Fried Rice",price=190,category="Chinese",image_url="https://hips.hearstapps.com/hmg-prod/images/delish-fried-rice-020-1543875572.jpg"),
        FoodItem(restaurant_id=8,name="Manchurian",price=210,category="Chinese",image_url="https://i.ytimg.com/vi/xkMbJCtaaqA/maxresdefault.jpg"),
        FoodItem(restaurant_id=8,name="Spring Roll",price=170,category="Chinese",image_url="https://redhousespice.com/wp-content/uploads/2021/12/whole-spring-rolls-and-halved-ones-scaled.jpg"),

        # ---------------- Restaurant 9 : Cafe Delight ----------------

        FoodItem(restaurant_id=9,name="Cold Shake Coffee",price=150,category="Beverages",image_url="https://tse2.mm.bing.net/th/id/OIP.4tqv_AVNh_jX3M87iDt63QHaLF?r=0&pid=ImgDet&w=184&h=276&c=7&dpr=1.3&o=7&rm=3"),
        FoodItem(restaurant_id=9,name="Cappuccino",price=180,category="Beverages",image_url="https://www.haushaltstipps.net/wp-content/uploads/cappucino-selber-machen.jpg"),
        FoodItem(restaurant_id=9,name="Latte",price=190,category="Beverages",image_url="https://img.magnific.com/premium-photo/magical-latte-art-cappuccino-coffee-foam-milk-cream-beverage-drink-design-beautiful-latte-art_162695-13882.jpg?w=1060"),
        FoodItem(restaurant_id=9,name="Mocha",price=200,category="Beverages",image_url="https://img.magnific.com/premium-psd/mocha-transparent-background_1046662-5120.jpg?w=996"),
        FoodItem(restaurant_id=9,name="Chocolate Shake",price=210,category="Beverages",image_url="https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=1200"),

        # ---------------- Restaurant 10 : Sweet Treats ----------------

        FoodItem(restaurant_id=10,name="Chocolate Cake",price=250,category="Dessert",image_url="https://static-assets-prod.fnp.com/images/pr/l/v20210325113750/rich-chocolate-splash-cake-half-kg_1.jpg"),
        FoodItem(restaurant_id=10,name="Brownie dark",price=180,category="Dessert",image_url="https://cdnnew.igp.com/f_auto,q_auto,t_pnopt12prodlp/products/p-truffle-ganache-luxe-347291-m.jpg"),
        FoodItem(restaurant_id=10,name="Ice Cream",price=120,category="Dessert",image_url="https://images.unsplash.com/photo-1570197788417-0e82375c9371?w=1200"),
        FoodItem(restaurant_id=10,name="Gulab Jamun",price=100,category="Dessert",image_url="https://th.bing.com/th/id/OSK.HEROdCelVn9RVLJxjUU6KymFITLpM8_nXZEIjwqFkUgGX1Q?r=0&o=7rm=3&rs=1&pid=ImgDetMain&o=7&rm=3"),
        FoodItem(restaurant_id=10,name="Rasmalai",price=140,category="Dessert",image_url="https://i.pinimg.com/originals/73/ba/b0/73bab0386ec25893245741eea2c94aff.jpg"),

    ]

    for food in foods:

        existing = (
            db.query(FoodItem)
            .filter(
                FoodItem.name == food.name,
                FoodItem.restaurant_id == food.restaurant_id
            )
            .first()
        )

        if existing:
            existing.image_url = food.image_url
            existing.price = food.price
            existing.category = food.category

        else:
            db.add(food)
    db.commit()
    return {"message": "✅ Foods inserted successfully"}

@app.get("/food")
def get_food(db:Session=Depends(get_db)):
    foods= db.query(FoodItem).all()
    result = []

    for food in foods:

        restaurant = db.query(Restaurant).filter(
            Restaurant.id == food.restaurant_id
        ).first()

        result.append({
            "id": food.id,
            "name": food.name,
            "price": food.price,
            "category": food.category,
            "image_url": food.image_url,
            "restaurant_id": food.restaurant_id,
            "restaurant_name":
                restaurant.name if restaurant else "Unknown",

            "rating":
                restaurant.rating if restaurant else 0,
            "location": restaurant.location if restaurant else "Not Available"
            
        })

    return result

    

@app.get("/food/{food_id}")
def get_food_by_id(food_id:int,
                   db:Session=Depends(get_db)):
    food=db.query(FoodItem).filter(
        FoodItem.id==food_id).first()
    if food is None:
        return{"error":"Food Not Found"}
    return food

@app.put("/food/{food_id}")
def update_food(food_id:int,
                food:FoodItemCreate,
                db:Session=Depends(get_db)):
    db_food=db.query(FoodItem).filter(
        FoodItem.id==food_id).first()
    if db_food is None:
        return{"error":"Food Not Found"}
    db_food.restaurant_id=food.restaurant_id
    db_food.name=food.name
    db_food.price=food.price
    db_food.category=food.category
    db_food.image_url=food.image_url
    db.commit()
    db.refresh(db_food)
    return db_food

@app.delete("/food/{food_id}")
def delete_food(food_id:int,
                   db:Session=Depends(get_db)):
    food=db.query(FoodItem).filter(
        FoodItem.id==food_id).first()
    if food is None:
        return{"error":"Food Not Found"}
    db.delete(food)
    db.commit()
    return {"message":"Food Deleted Successfully."}



# User Database
from schemas import UserCreate
from model import User
@app.post("/users")
def create_user(user:UserCreate,
                db:Session=Depends(get_db)):
    new_user=User(name=user.name,
                  email=user.email,
                  password=hash_password(user.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.get("/users")
def get_users(db:Session=Depends(get_db)):
    return db.query(User).all()

@app.get("/users/{user_id}")
def get_user(user_id:int,
             db:Session=Depends(get_db)):
    user=db.query(User).filter(
        User.id==user_id).first()
    if user is None:
        return{"error":"User not Found "}
    return user

@app.put("/user/{user_id}")
def update_user(user_id:int,
                user:UserCreate,
                db:Session=Depends(get_db)):
    db_user=db.query(User).filter(
        User.id==user_id).first()
    if db_user is None:
        return{"error":"User Not Found"}
    db_user.name=user.name
    db_user.email=user.email
    db_user.password = hash_password(user.password)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.delete("/user/{user_id}")
def delete_user(user_id:int,
                db:Session=Depends(get_db)):
    user=db.query(User).filter(User.id==user_id).first()
    if user is None:
        return{"error":"User Not Found"}
    db.delete(user)
    db.commit()
    return{"message":"User Deleted"} 

# cart database
from model import Cart 
from schemas import CartCreate

@app.post("/cart")
def add_to_cart(cart:CartCreate,
                db:Session=Depends(get_db)):
    existing_item = db.query(Cart).filter(
        Cart.user_id == cart.user_id,
        Cart.food_id == cart.food_id
    ).first()

    # 👉 IF ALREADY EXISTS → INCREASE QUANTITY
    if existing_item:
        existing_item.quantity += cart.quantity
        db.commit()
        db.refresh(existing_item)
        return existing_item
    
    new_cart=Cart(user_id=cart.user_id,
                  food_id=cart.food_id,
                  quantity=cart.quantity)
    db.add(new_cart)
    db.commit()
    db.refresh(new_cart)
    return new_cart

@app.get("/cart/{user_id}")
def get_user_cart(user_id:int, db:Session=Depends(get_db)):

    cart_items = db.query(Cart).filter(Cart.user_id == user_id).all()

    result = []

    for item in cart_items:
        food = db.query(FoodItem).filter(FoodItem.id == item.food_id).first()

        result.append({
            "cart_id": item.id,
            "food_name": food.name,
            "price": food.price,
            "image_url": food.image_url,
            "quantity": item.quantity
        })

    return result

@app.get("/cart/{cart_id}")
def get_cart_by_id(cart_id:int,
             db:Session=Depends(get_db)):
    cart=db.query(Cart).filter(
        Cart.id==cart_id).first()
    if cart is None:
        return{"error":"Cart item not Found "}
    return cart

@app.put("/cart/{cart_id}")
def update_cart(cart_id:int,
                cart:CartCreate,
                db:Session=Depends(get_db)):
    db_cart=db.query(Cart).filter(
        Cart.id==cart_id).first()
    if db_cart is None:
        return{"error":"Cart items Not Found"}
    db_cart.user_id=cart.user_id
    db_cart.food_id=cart.food_id
    db_cart.quantity=cart.quantity
    db.commit()
    db.refresh(db_cart)
    return db_cart

@app.delete("/cart/{cart_id}")
def delete_cart(cart_id:int,
                db:Session=Depends(get_db)):
    cart=db.query(Cart).filter(Cart.id==cart_id).first()
    if cart is None:
        return{"error":"Cart Item Not Found"}
    db.delete(cart)
    db.commit()
    return{"message":"Cart Item Deleted"} 

#Address Database
from model import Address
from schemas import AddressCreate

@app.post("/address")
def create_address(address:AddressCreate,
                db:Session=Depends(get_db)):
    new_address=Address(user_id=address.user_id,
                  city=address.city,
                  area=address.area,
                  pincode=address.pincode)
    db.add(new_address)
    db.commit()
    db.refresh(new_address)
    return new_address

@app.get("/address")
def get_address(db:Session=Depends(get_db)):
    return db.query(Address).all()

@app.get("/address/{address_id}")
def get_address(address_id:int,
             db:Session=Depends(get_db)):
    address=db.query(Address).filter(
        Address.id==address_id).first()
    if address is None:
        return{"error":"Address not Found "}
    return address

@app.put("/address/{address_id}")
def update_address(address_id:int,
                address:AddressCreate,
                db:Session=Depends(get_db)):
    db_address=db.query(Address).filter(
        Address.id==address_id).first()
    if db_address is None:
        return{"error":"Address Not Found"}
    db_address.user_id=address.user_id
    db_address.city=address.city
    db_address.area=address.area
    db_address.pincode=address.pincode
    db.commit()
    db.refresh(db_address)
    return db_address

@app.delete("/address/{address_id}")
def delete_address(address_id:int,
                db:Session=Depends(get_db)):
    address=db.query(Address).filter(Address.id==address_id).first()
    if address is None:
        return{"error":"Address Not Found"}
    db.delete(address)
    db.commit()
    return{"message":"Address Deleted"} 

# Order Database
from model import Order
from schemas import OrderCreate

@app.post("/orders")
def create_order(order:OrderCreate,
                db:Session=Depends(get_db)):
    cart_items = db.query(Cart).filter(
        Cart.user_id == order.user_id
    ).all()

    if not cart_items:
        raise HTTPException(
            status_code=400,
            detail="Cart is Empty"
        )
    total_amount = 0

    for item in cart_items:
        food = db.query(FoodItem).filter(
            FoodItem.id == item.food_id
        ).first()

        total_amount += food.price * item.quantity

    new_order=Order(user_id=order.user_id,
                  address_id=order.address_id,
                  total_amount=total_amount,
                  status=order.status,
                  payment_method=order.payment_method)
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    new_payment = Payment(
        order_id=new_order.id,
        amount=total_amount,
        status="Not Paid"
    )

    db.add(new_payment)
    db.commit()
    for item in cart_items:
        food=db.query(FoodItem).filter(
            FoodItem.id==item.food_id).first()
        order_item=OrderItem(order_id=new_order.id,
                             food_id=item.food_id,
                             quantity=item.quantity,
                             price=food.price)
        db.add(order_item)
    db.commit()
    for item in cart_items:
        db.delete(item)
    db.commit()
    return new_order

@app.get("/orders")
def get_orders(db:Session=Depends(get_db)):
    orders = db.query(Order).all()
    result = []
    for o in orders:
        payment = db.query(Payment).filter(Payment.order_id == o.id).first()

        result.append({
            "id": o.id,
            "total_amount": o.total_amount,
            "status": o.status,
            "payment_status": payment.status if payment else "Paid"
        })

    return result

@app.get("/orders/{order_id}")
def get_order_by_id(order_id:int,
             db:Session=Depends(get_db)):
    order=db.query(Order).filter(
        Order.id==order_id).first()
    if order is None:
        return{"error":"Order not Found "}
    return {
        "id": order.id,
        "total_amount": order.total_amount,
        "status": order.status,
        "created_at": order.created_at,
        "address_id": order.address_id,
        "payment_status":
            order.payment.status if order.payment else "Paid"
    }

@app.get("/orders/user/{user_id}")
def get_user_orders(user_id:int,
                    db:Session=Depends(get_db)):
    orders=db.query(Order).filter(Order.user_id==user_id).all()
    if not orders:
        return{"error":"No Orders Found"}
    result = []

    for order in orders:

        payment = db.query(Payment).filter(
            Payment.order_id == order.id
        ).first()

        order_data = {
            "id": order.id,
            "user_id": order.user_id,
            "address_id": order.address_id,
            "status": order.status,
            "total_amount": order.total_amount,
            "created_at": order.created_at,
            "payment": payment   # ✅ IMPORTANT
        }

        result.append(order_data)

    return result

@app.get("/orders/{order_id}/items")
def get_order_items_by_order(order_id:int,
                             db:Session=Depends(get_db)):
    items=db.query(OrderItem).filter(
        OrderItem.order_id==order_id).all()
    result = []
    for item in items:

        food = db.query(FoodItem).filter(
            FoodItem.id == item.food_id
        ).first()

        result.append({
            "food_name": food.name if food else "Deleted Item",
            "quantity": item.quantity,
            "price": item.price
        })

    return result
        
        
@app.put("/orders/{order_id}/status")
def update_order_status(order_id:int,
                        status:str,
                        db:Session=Depends(get_db)):
    allowed_status=["Pending","Confirmed","Preparing","Out For Delivery","Delivered","Cancelled"]
    if status not in allowed_status:
        raise HTTPException(status_code=400, detail="Invalid Status")

    order=db.query(Order).filter(
        Order.id==order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order Not Found")
    order.status=status
    payment = db.query(Payment).filter(Payment.order_id==order_id).first()
    if payment and status == "Confirmed":
        payment.status = "Paid"

    db.commit()
    return order
@app.put("/orders/{order_id}/auto-confirm")
def auto_confirm(order_id:int, db:Session=Depends(get_db)):

    order = db.query(Order).filter(Order.id==order_id).first()

    if not order:
        return {"error":"Order Not Found"}
    order.status = "Confirmed"

    db.commit()
    db.refresh(order)
    return order

@app.put("/orders/{order_id}")
def update_order(order_id:int,
                order:OrderCreate,
                db:Session=Depends(get_db)):
    db_order=db.query(Order).filter(
        Order.id==order_id).first()
    if db_order is None:
        return{"error":"Order Not Found"}
    db_order.user_id=order.user_id
    db_order.address_id=order.address_id
    db_order.status=order.status
    db_order.payment_method=order.payment_method
    db.commit()
    db.refresh(db_order)
    return db_order

@app.delete("/orders/{order_id}")
def delete_order(order_id:int,
                db:Session=Depends(get_db)):
    order=db.query(Order).filter(Order.id==order_id).first()
    if order is None:
        return{"error":"Order Not Found"}
    db.delete(order)
    db.commit()
    return{"message":"Order Deleted"} 

# OrderItem Database
from model import OrderItem
from schemas import OrderItemCreate

@app.post("/order-items")
def create_order_item(item:OrderItemCreate,
                db:Session=Depends(get_db)):
    new_item=OrderItem(order_id=item.order_id,
                  food_id=item.food_id,
                  quantity=item.quantity,
                  price=item.price)
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item

@app.get("/order-items")
def get_order_items(db:Session=Depends(get_db)):
    return db.query(OrderItem).all()

@app.get("/order-items/{item_id}")
def get_order_item_by_id(item_id:int,
             db:Session=Depends(get_db)):
    item=db.query(OrderItem).filter(
        OrderItem.id==item_id).first()
    if item is None:
        return{"error":"Order Item not Found "}
    return item

@app.put("/order-items/{item_id}")
def update_order_item(item_id:int,
                item:OrderItemCreate,
                db:Session=Depends(get_db)):
    db_item=db.query(OrderItem).filter(
        OrderItem.id==item_id).first()
    if db_item is None:
        return{"error":"Order Item Not Found"}
    db_item.order_id=item.order_id
    db_item.food_id=item.food_id
    db_item.quantity=item.quantity
    db_item.price=item.price
    db.commit()
    db.refresh(db_item)
    return db_item

@app.delete("/order-items/{item_id}")
def delete_order_item(item_id:int,
                db:Session=Depends(get_db)):
    item=db.query(OrderItem).filter(OrderItem.id==item_id).first()
    if item is None:
        return{"error":"Order Item Not Found"}
    db.delete(item)
    db.commit()
    return{"message":"Order Item Deleted"}

# password Table
import bcrypt
from schemas import LoginRequest
from auth import create_token

def hash_password(password:str):
    return bcrypt.hashpw(password.encode('utf-8'),
                         bcrypt.gensalt()).decode('utf-8')  
    
def verify_password(plain_password:str,
                    hashed_password:str):
    return bcrypt.checkpw(
        plain_password.encode('utf-8'),
        hashed_password.encode('utf-8')
        )

@app.post("/login")
def login(login_data:LoginRequest,
          db:Session=Depends(get_db)):
    user=db.query(User).filter(User.email==login_data.email).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User Not Found")
    
    if not verify_password(login_data.password,
                           user.password):
        raise HTTPException(status_code=401, detail="Invalid Password")
    
    token=create_token({"user_id":user.id})
    
    return{"message":"Login Successfull",
           "access_token":token,
           "token_type":"bearer",
           "user_id":user.id,
           "name":user.name}
    
@app.get("/food/search/{food_name}")
def search_food(food_name:str,
                db:Session=Depends(get_db)):
    foods=db.query(FoodItem).filter(FoodItem.name.ilike(f"%{food_name}%")).all()
    result = []

    for food in foods:

        restaurant = db.query(Restaurant).filter(
            Restaurant.id == food.restaurant_id
        ).first()

        result.append({
            "id": food.id,
            "name": food.name,
            "price": food.price,
            "image_url": food.image_url,
            "restaurant_id": food.restaurant_id,
            "category": food.category,
            "restaurant_name": restaurant.name if restaurant else "",
            "rating": restaurant.rating if restaurant else "",
            "location": restaurant.location if restaurant else ""
        })

    return result

@app.get("/food/filter/price/{max_price}")
def filter_price(max_price:float,
                 db:Session=Depends(get_db)):
    foods=db.query(FoodItem).filter(FoodItem.price<=max_price).all()
    if not foods:
        return{"error":"FoodItem Not Found"}
    return foods

@app.get("/food/filter/category/{category}")
def filter_category(category:str,
                    db:Session=Depends(get_db)):
    foods=db.query(FoodItem).filter(FoodItem.category==category).all()
    result = []

    for food in foods:

        restaurant = db.query(Restaurant).filter(
            Restaurant.id == food.restaurant_id
        ).first()

        result.append({
            "id": food.id,
            "name": food.name,
            "price": food.price,
            "image_url": food.image_url,
            "restaurant_id": food.restaurant_id,
            "category": food.category,
            "restaurant_name": restaurant.name if restaurant else "",
            "rating": restaurant.rating if restaurant else "",
            "location": restaurant.location if restaurant else ""
        })

    return result

#payment Database
from model import Payment
from schemas import PaymentCreate
@app.post("/payment")
def create_payment(payment: PaymentCreate, 
                   db: Session = Depends(get_db)):
    order=db.query(Order).filter(
        Order.id==payment.order_id).first()
    if not order:
        raise HTTPException(status_code=404,
                            detail="Order Not Found")
    new_payment = Payment(
        order_id=payment.order_id,
        amount=order.total_amount,
        status="Paid"
    )
    db.add(new_payment)
    order.payment_status = "Paid"
    db.commit()
    db.refresh(new_payment)
    return new_payment
    
@app.get("/payment/{order_id}")
def get_payment(order_id: int, db: Session = Depends(get_db)):
    payment = db.query(Payment).filter(
        Payment.order_id == order_id
    ).first()

    if not payment:
        raise HTTPException(
            status_code=404,
            detail="Payment Not Found"
        )
    return payment
@app.get("/payment/user/{user_id}")
def get_user_payments(user_id:int,
                      db:Session=Depends(get_db)):
    payments=db.query(Payment).join(Order,Payment.order_id==Order.id).filter(
        Order.user_id==user_id).all()
    if not payments:
        return[]
    return payments    

@app.put("/payment/{payment_id}")
def update_payment(payment_id: int, status: str, db: Session = Depends(get_db)):

    payment = db.query(Payment).filter(
        Payment.id == payment_id
    ).first()

    if not payment:
        raise HTTPException(404, "Payment Not Found")

    payment.status = status

    db.commit()
    db.refresh(payment)
    return payment

@app.get("/categories")
def get_categories(db: Session = Depends(get_db)):

    categories = (
        db.query(FoodItem.category)
        .distinct()
        .all()
    )
    clean_categories = []

    for c in categories:
        if c[0]:
            clean_categories.append(c[0].strip())

    return list(set(clean_categories))


from schemas import ChatRequest
import json
import re
chat_sessions = {}

def get_ai_intent(message):

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": """
You are an AI assistant.

Classify user messages.
Return unknown for any reporting, analytics, listing, searching, counting, filtering, revenue, or database query. 
Use intents only for conversational greetings and cart/order actions.

Return ONLY valid JSON.

Possible intents:

hello
thanks
bye
help

add_to_cart
add_multiple_to_cart
view_cart
remove_from_cart
place_order
pending_orders
track_order
cancel_order
my_orders
my_user_id
my_profile
show_user
show_user_name
update_order_status
latest_order_status
add_to_previous_order
recommend_by_category
track_order_message
unknown

Example:

User:
Add 2 Pav Bhaji and 1 Samosa to my cart

Return:

{
  "intent":"add_multiple_to_cart",
  "items":[
    {
      "food_name":"Pav Bhaji",
      "quantity":2
    },
    {
      "food_name":"Samosa",
      "quantity":1
    }
  ]
}

User:
Add cheese burger to cart

Return:
{
 "intent":"add_to_cart",
 "food_name":"cheese burger",
 "quantity":1
}
User:
Remove pizza from cart

Return:
{
  "intent":"remove_from_cart",
  "food_name":"pizza"
}

User:
Delete burger

Return:
{
  "intent":"remove_from_cart",
  "food_name":"burger"
}

User:
Show my cart

Return:
{
  "intent":"view_cart"
}

User:
Place my order

Return:
{
  "intent":"place_order"
}

User:
Track my order

Return:
{
  "intent":"track_order"
}

User:
Cancel my order

Return:
{
  "intent":"cancel_order"
}
User: my previous order
Return:
{
  "intent":"my_orders"
}

User: show my previous orders
Return:
{
  "intent":"my_orders"
}

User:
Add cheese burger to my previous order

Return:
{
  "intent":"add_to_previous_order",
  "food_name":"cheese burger"
}
User:
My orders

Return:
{
    "intent":"my_orders"
}

User:
Show my orders

Return:
{
    "intent":"my_orders"
}

User:
Order history

Return:
{
    "intent":"my_orders"
}

User:
Show order history

Return:
{
    "intent":"my_orders"
}
User:
What is my user id

Return:
{
  "intent":"my_user_id"
}

User:
Show user 5

Return:
{
  "intent":"show_user",
  "user_id":5
}

User:
Who is Rahul

Return:
{
  "intent":"show_user_name",
  "user_name":"Rahul"
}

User:
My order status

Return:
{
  "intent":"latest_order_status"
}

User:
View order status

Return:
{
  "intent":"latest_order_status"
}

User:
Current order status

Return:
{
  "intent":"latest_order_status"
}

User:
Latest order status

Return:
{
  "intent":"latest_order_status"
}

User:
Pending orders

Return:
{
    "intent":"pending_orders"
}

User:
All pending orders

Return:
{
    "intent":"pending_orders"
}

User:
Show pending orders

Return:
{
    "intent":"pending_orders"
}
User:
Suggest me Italian food

Return:
{
  "intent":"recommend_by_category",
  "category":"Italian"
}

User:
Suggest me South Indian food

Return:
{
  "intent":"recommend_by_category",
  "category":"South Indian"
}

User:
Suggest me desserts

Return:
{
  "intent":"recommend_by_category",
  "category":"Dessert"
}

User:
Suggest me beverages

Return:
{
  "intent":"recommend_by_category",
  "category":"Beverages"
}

User:
Suggest me veg snacks

Return:
{
  "intent":"recommend_by_category",
  "category":"Veg Snacks"
}
User:
Recommend something

Return:
{
  "intent":"recommend_food"
}

User:
Suggest food

Return:
{
  "intent":"recommend_food"
}

User:
What should I eat?

Return:
{
  "intent":"recommend_food"
}

User:
Recommend me something

Return:
{
  "intent":"recommend_food"
}
User:
Where is my order?

Return:
{
  "intent":"track_order_message"
}

User:
When will my order arrive?

Return:
{
  "intent":"track_order_message"
}

User:
Where's my order?

Return:
{
  "intent":"track_order_message"
}
"""
            },
            {
                "role": "user",
                "content": message
            }
        ]
    )

    text = response.choices[0].message.content.strip()

    text = text.replace("```json", "")
    text = text.replace("```", "").strip()

    try:
        return json.loads(text)
    except:
        return {"intent": "unknown"}
def generate_sql(question):

    prompt = f"""
You are an expert SQL Generator.

You have to generate ONLY SQLite SQL.
=========================
SQL RULES
=========================

Generate ONLY SQLite SELECT SQL.

Rules:

1. Return only SQL.
2. No explanation.
3. No markdown.
4. Never use INSERT, UPDATE, DELETE, DROP, ALTER, CREATE.
5. Always generate valid SQLite query.
6. Use JOIN when data exists in multiple tables.
7. Use COUNT() for counting records.
8. Use SUM() for revenue or total spending.
9. Use AVG() for average values.
10. Use ORDER BY DESC LIMIT 1 for highest/top/latest.
11. Use ORDER BY ASC LIMIT 1 for lowest/cheapest/oldest.
12. Apply all conditions mentioned by the user.
13. Never ignore filters like user id, status, date, price.
User location always comes from address table.
1.   For user city/area/pincode queries, always JOIN users with address.

2. Restaurant location always comes from restaurants table.
   For restaurant city/location queries, use restaurants.location.

3. Never confuse user address location with restaurant location.
Use these exact order status values only:

Pending
Confirmed
Preparing
Out For Delivery
Delivered
Cancelled

Never change their spelling or capitalization.
Treat these words as same.
If the user asks only for a month name (e.g. June revenue, July orders),
do NOT hardcode any year.
If the user asks about their own profile, account, or details,
ALWAYS use CURRENT_USER_ID.
Never hardcode user IDs like 1,2,3,4,5.

=========================
WORD MEANING
=========================

show = list = display = fetch

user = customer

food = item = dish

restaurant = hotel

payment = transaction

revenue = earning = income

highest = top = maximum

lowest = minimum = cheapest

latest = newest

oldest = first

Month Mapping

January = 01
February = 02
March = 03
April = 04
May = 05
June = 06
July = 07
August = 08
September = 09
October = 10
November = 11
December = 12

=========================
DATABASE
=========================

TABLE users
----------------
id
name
email

TABLE restaurants
----------------
id
name
location
rating

TABLE food_items
----------------
id
name
price
category
restaurant_id

TABLE cart
----------------
id
user_id
food_id
quantity

TABLE orders
----------------
id
user_id
address_id
total_amount
status
payment_method
created_at

TABLE order_items
----------------
id
order_id
food_id
quantity
price

TABLE payments
----------------
id
order_id
amount
status

TABLE addresses
----------------
id
user_id
city
area
pincode

=========================
RELATIONSHIPS
=========================

food_items.restaurant_id = restaurants.id

cart.food_id = food_items.id

cart.user_id = users.id

orders.user_id = users.id

orders.id = order_items.order_id

order_items.food_id = food_items.id

payments.order_id = orders.id

addresses.user_id = users.id

orders.address_id = addresses.id

=========================
Examples

=========================
Examples
=========================

Question:
User 5 information

SQL:
SELECT *
FROM users
WHERE id=5;

-------------------------

Question:
All users

SQL:
SELECT *
FROM users;

-------------------------

Question:
Total users

SQL:
SELECT COUNT(*)
FROM users;

-------------------------

Question:
User 3 orders

SQL:
SELECT *
FROM orders
WHERE user_id=3;

-------------------------

Question:
Pending orders

SQL:
SELECT *
FROM orders
WHERE status='Pending';

-------------------------

Question:
User 6 pending orders

SQL:
SELECT *
FROM orders
WHERE user_id=6
AND status='Pending';

-------------------------

Question:
Latest order

SQL:
SELECT *
FROM orders
ORDER BY created_at DESC
LIMIT 1;

-------------------------

Question:
Total orders

SQL:
SELECT COUNT(*)
FROM orders;

-------------------------

Question:
Pizza

SQL:
SELECT *
FROM food_items
WHERE name LIKE '%Pizza%';

-------------------------

Question:
Chinese food

SQL:
SELECT *
FROM food_items
WHERE category='Chinese';

-------------------------

Question:
Cheapest food

SQL:
SELECT *
FROM food_items
ORDER BY price ASC
LIMIT 1;

-------------------------

Question:
Most expensive food

SQL:
SELECT *
FROM food_items
ORDER BY price DESC
LIMIT 1;

-------------------------

Question:
All restaurants

SQL:
SELECT *
FROM restaurants;

-------------------------

Question:
raigad menu

SQL:
SELECT food_items.*
FROM food_items
JOIN restaurants
ON food_items.restaurant_id = restaurants.id
WHERE restaurants.name='raigad';

-------------------------

Question:
User 3 cart

SQL:
SELECT
food_items.name,
cart.quantity,
food_items.price
FROM cart
JOIN food_items
ON cart.food_id=food_items.id
WHERE cart.user_id=3;

-------------------------

Question:
User 2 payments

SQL:
SELECT payments.*
FROM payments
JOIN orders
ON payments.order_id=orders.id
WHERE orders.user_id=2;

-------------------------

Question:
Total revenue

SQL:
SELECT SUM(total_amount)
FROM orders;

-------------------------

Question:
June month revenue

SQL:
SELECT SUM(total_amount)
FROM orders
WHERE strftime('%Y-%m', created_at) = '2026-06';

------------------------------

Question:
Most ordered food

SQL:
SELECT
food_items.name,
SUM(order_items.quantity) AS total_orders
FROM food_items
JOIN order_items
ON food_items.id=order_items.food_id
GROUP BY food_items.id
ORDER BY total_orders DESC
LIMIT 1;

-------------------------

Question:
Least ordered food

SQL:
SELECT
food_items.name,
SUM(order_items.quantity) AS total_orders
FROM food_items
JOIN order_items
ON food_items.id=order_items.food_id
GROUP BY food_items.id
ORDER BY total_orders ASC
LIMIT 1;

-------------------------

Question:
User 5 address

SQL:
SELECT *
FROM addresses
WHERE user_id=5;

-------------------------

Question:
Highest rated restaurant

SQL:
SELECT *
FROM restaurants
ORDER BY rating DESC
LIMIT 1;

-------------------------

Question:
Food under 200

SQL:
SELECT *
FROM food_items
WHERE price<=200;

-------------------------

Question:
Average food price

SQL:
SELECT AVG(price)
FROM food_items;

-------------------------

Question:
Today's orders

SQL:
SELECT *
FROM orders
WHERE DATE(created_at)=DATE('now');

-------------------------

Question:
Orders this month

SQL:
SELECT *
FROM orders
WHERE strftime('%Y-%m',created_at)=strftime('%Y-%m','now');

-------------------------

Question:
User 5 latest order

SQL:
SELECT *
FROM orders
WHERE user_id=5
ORDER BY created_at DESC
LIMIT 1;



Question:
{question}

SQL:
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        temperature=0,
            messages=[
            {
                "role": "system",
                "content": prompt
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    sql = response.choices[0].message.content
    sql = sql.replace("```sql", "")
    sql = sql.replace("```", "")
    sql = sql.strip()

    if ";" in sql:
        sql = sql.split(";")[0] + ";"
    print(sql)
    return sql

def format_answer(question, rows):

    prompt = f"""
You are an AI Food Delivery Assistant.

The user asked:

{question}

The database returned:

{rows}

Convert the database result into a friendly answer.

Rules:
1. Return ONLY the final answer.
2. Do NOT mention SQL.
3. Do NOT show tuples or brackets.
4. Use bullet points and emojis where appropriate.
5. Use ONLY ₹ for currency.
6. Never use $.
7. Convert every amount to ₹.
8. If there is only one value (COUNT, SUM, AVG), return it naturally.
9. If rows contain multiple records, list them clearly.
10. If no data exists, simply reply:
❌ No data found.
Never mention driver_id.
Never mention coupon_id.
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": prompt
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response.choices[0].message.content.strip()

@app.post("/chat")
def chat(req: ChatRequest, db: Session = Depends(get_db)):

    msg = req.message.lower().strip()
    
    intent = get_ai_intent(msg)
    print("INTENT RESPONSE:", intent)

    if intent["intent"] == "hello":
        return {"reply": "👋 Hello! How can I help you today?"}

    if intent["intent"] == "thanks":
        return {"reply": "😊 You're welcome!"}

    if intent["intent"] == "bye":
        return {"reply": "👋 Goodbye! Have a great day!"}

    if intent["intent"] == "help":
        return {
            "reply": "🍔 You can ask me about foods, restaurants, orders, payments, revenue, users, and more."
        }
        
    if intent.get("intent") == "my_user_id":
        return {
            "reply": f"🆔 Your User ID is {req.user_id}"
        }
        
    if req.user_id in chat_sessions:

        session = chat_sessions[req.user_id]

        if session["step"] == "waiting_for_address":

            session["address"] = req.message

            session["step"] = "waiting_for_payment"

            return {
                "reply": """💳 Choose Payment Method

    1️⃣ UPI
    2️⃣ Card
    3️⃣ Cash On Delivery
    """
            }

        elif session["step"] == "waiting_for_payment":

            session["payment"] = req.message.strip().lower()

            payment_map = {
                "1": "UPI",
                "2": "Card",
                "3": "Cash On Delivery",
                "upi": "UPI",
                "card": "Card",
                "cash on delivery": "Cash On Delivery",
                "cod": "Cash On Delivery"
            }

            payment = payment_map.get(session["payment"])

            if not payment:
                return {
                    "reply": """❌ Invalid payment method.

         1️⃣ UPI
         2️⃣ Card
         3️⃣ Cash On Delivery
        """
                }

            address_text = session["address"]

            parts = address_text.split(",")

            city = ""
            area = ""
            pincode = ""

            if len(parts) >= 3:

                area = parts[0].strip()
                city = parts[1].strip()
                pincode = parts[2].strip()

            else:

                area = address_text

            address = Address(
                user_id=req.user_id,
                city=city,
                area=area,
                pincode=pincode
            )

            db.add(address)
            db.commit()
            db.refresh(address)
            cart_items = db.query(Cart).filter(
                Cart.user_id == req.user_id
            ).all()
            
            if not cart_items:
                del chat_sessions[req.user_id]
                return {
                    "reply": "🛒 Your cart is empty."
                }

            total = 0

            for item in cart_items:

                food = db.query(FoodItem).filter(
                    FoodItem.id == item.food_id
                ).first()

                total += food.price * item.quantity
            order = Order(
                user_id=req.user_id,
                address_id=address.id,
                total_amount=total,
                payment_method=payment,
                status="Pending"
            )
            db.add(order)
            db.commit()
            db.refresh(order)

    # Save Order Items
            for item in cart_items:

                food = db.query(FoodItem).filter(
                    FoodItem.id == item.food_id
                ).first()

                order_item = OrderItem(
                    order_id=order.id,
                    food_id=item.food_id,
                    quantity=item.quantity,
                    price=food.price
                )

                db.add(order_item)
            db.commit()

    # Clear Cart
            db.query(Cart).filter(
                Cart.user_id == req.user_id
            ).delete()

            db.commit()

    # End Chat Session
            del chat_sessions[req.user_id]

            return {
                "reply": f"""✅ Order Placed Successfully 🎉

        🧾 Order ID : {order.id}

        📍 Address :
        {area}, {city} - {pincode}

        💳 Payment :
        {payment}

        💰 Total :
        ₹{total}

    🚚 Status :
    Pending
    """
        }
        
    if intent.get("intent") == "add_to_cart":
        food_name = intent.get("food_name")
        quantity = intent.get("quantity",1)
        food = db.query(FoodItem).filter(
            FoodItem.name.ilike(f"%{food_name}%")
        ).first()

        if not food:
            return {
                "reply": "❌ Food not found."
            }

        cart_item = Cart(
            user_id=req.user_id,
            food_id=food.id,
            quantity=quantity
        )

        db.add(cart_item)
        db.commit()
        return {
            "reply": f"✅ {food.name} added to your cart."
        }
        
    if intent.get("intent") == "add_multiple_to_cart":

        added = []

        for item in intent.get("items", []):

            food = (
                db.query(FoodItem)
                .filter(FoodItem.name.ilike(f"%{item['food_name']}%"))
                .first()
            )

            if not food:
                continue

            cart = (
                db.query(Cart)
                .filter(
                    Cart.user_id == req.user_id,
                    Cart.food_id == food.id
                )
                .first()
            )

            if cart:
                cart.quantity += item["quantity"]
            else:
                cart = Cart(
                    user_id=req.user_id,
                    food_id=food.id,
                    quantity=item["quantity"]
                )
                db.add(cart)

            added.append(
                f"✅ {item['quantity']} x {food.name}"
            )

        db.commit()

        if not added:
            return {
                "reply":"❌ No food found."
            }

        return {
            "reply":"Items added successfully.\n\n" + "\n".join(added)
        }
    
    if intent.get("intent") == "remove_from_cart":

        food_name = intent.get("food_name")

        food = db.query(FoodItem).filter(
            FoodItem.name.ilike(f"%{food_name}%")
        ).first()

        if not food:
            return {
                "reply": "❌ Food not found."
            }

        cart = db.query(Cart).filter(
            Cart.user_id == req.user_id,
            Cart.food_id == food.id
        ).first()

        if not cart:
            return {
                "reply": f"❌ {food.name} is not in your cart."
            }

        db.delete(cart)
        db.commit()

        return {
            "reply": f"🗑️ {food.name} removed from your cart."
        }
        
    if intent.get("intent") == "latest_order_status":

        order = (
            db.query(Order)
            .filter(Order.user_id == req.user_id)
            .order_by(Order.id.desc())
            .first()
        )

        if not order:
            return {
                "reply": "❌ You have not placed any orders yet."
            }
        items = (
            db.query(OrderItem, FoodItem)
            .join(FoodItem, OrderItem.food_id == FoodItem.id)
            .filter(OrderItem.order_id == order.id)
            .all()
        )

        food_details = ""

        for order_item, food in items:

            food_details += (
                f"🍔 {food.name}\n"
                f"📦 Quantity : {order_item.quantity}\n\n"
            )
        return {
            "reply": f"""📦 Your Latest Order

        🧾 Order ID : {order.id}

        🚚 Status : {order.status}

        💰 Total : ₹{order.total_amount}

        🍽️ Ordered Items
        {food_details}
        """
        }
        
    if intent.get("intent") == "add_to_previous_order":

        return {
            "reply": """⚠️ Sorry! Once an order is placed, it cannot be modified.

    🛒 I can add this item to your cart for your next order."""
        }
        
    if intent.get("intent") == "view_cart":

        cart_items = (
            db.query(Cart, FoodItem)
            .join(FoodItem, Cart.food_id == FoodItem.id)
            .filter(Cart.user_id == req.user_id)
            .all()
        )

        if not cart_items:
            return {
                "reply": "🛒 Your cart is empty."
            }

        data = []
        total = 0

        for cart, food in cart_items:

            subtotal = food.price * cart.quantity
            total += subtotal

            data.append({
                "food_name": food.name,
                "price": food.price,
                "quantity": cart.quantity,
                "total": subtotal
            })

        return {
            "reply": f"🛒 Your cart contains {len(data)} item(s).\n💰 Total = ₹{total}",
            "data": data
        }
        
    if intent.get("intent") == "recommend_by_category":

        category = intent.get("category")

        foods = (
            db.query(FoodItem)
            .filter(FoodItem.category.ilike(f"%{category}%"))
            .all()
        )

        if not foods:
            return {
                "reply": f"❌ No {category} items found."
            }

        data = []

        for food in foods:

            data.append({
                "food_name": food.name,
                "price": food.price
            })

        return {
            "reply": f"🍽️ {category} Items",
            "data": data
        }
        
    if intent.get("intent") == "place_order":

        cart_items = db.query(Cart).filter(
            Cart.user_id == req.user_id
        ).all()

        if not cart_items:
            return {
                "reply": "🛒 Your cart is empty."
            }

        chat_sessions[req.user_id] = {
            "step": "waiting_for_address"
        }

        return {
            "reply": "📍 Please enter your delivery address."
        }
        
    if intent.get("intent") == "track_order":

        order = (
            db.query(Order)
            .filter(Order.user_id == req.user_id)
            .order_by(Order.created_at.desc())
            .first()
        )

        if not order:
            return {
                "reply": "❌ You have not placed any order yet."
            }

        return {
            "reply": f"""📦 Order Status

🧾 Order ID : {order.id}

📌 Status : {order.status}

💰 Total : ₹{order.total_amount}
"""
        }
        
    if intent.get("intent") == "cancel_order":

        order = (
            db.query(Order)
            .filter(
                Order.user_id == req.user_id,
                Order.status == "Pending"
            )
            .order_by(Order.id.desc())
            .first()
        )

        if not order:
            return {
                "reply": "❌ No pending order found."
            }

        order.status = "Cancelled"

        db.commit()

        return {
            "reply": f"❌ Order #{order.id} has been cancelled."
        }
        
    if intent.get("intent") == "pending_orders":

        orders = (
            db.query(Order)
            .filter(Order.status == "Pending")
            .order_by(Order.created_at.desc())
            .all()
        )

        if not orders:
            return {
                "reply": "✅ No pending orders found."
            }

        data = []

        for order in orders:
            data.append({
                "order_id": order.id,
                "status": order.status,
                "total": order.total_amount
            })

        return {
            "reply": f"📦 Pending Orders ({len(data)})",
            "data": data
        }
    if intent.get("intent") == "track_order_message":

        return {
            "reply": "🚚 Your order is on the way!\n\nEstimated delivery time: 25-35 minutes.\n\nThank you for your patience 😊"
        }
        
    if intent.get("intent") == "my_orders":

        orders = (
            db.query(Order)
            .filter(Order.user_id == req.user_id)
            .order_by(Order.created_at.desc())
            .all()
        )

        if not orders:
            return {
                "reply": "📦 You have not placed any orders yet."
            }

        data = []

        for order in orders:

            order_data = {
                "order_id": order.id,
                "status": order.status,
                "total": order.total_amount,
                "items": []
            }
            items = (
                db.query(
                    FoodItem.name,
                    func.sum(OrderItem.quantity).label("quantity")
                )
                .join(FoodItem, OrderItem.food_id == FoodItem.id)
                .filter(OrderItem.order_id == order.id)
                .group_by(FoodItem.id, FoodItem.name)
                .all()
            )

            for food_name, quantity in items:

                order_data["items"].append({
                "food_name": food_name,
                "quantity": quantity
            })
            data.append(order_data)
        return {
            "reply": "📦 Here are your previous orders:",
            "data": data
        }
        
    if intent.get("intent") == "update_order_status":

        order_id = intent.get("order_id")
        status = intent.get("status")

        if not order_id:
            return {
                "reply": "❌ Please provide the order ID."
            }

        if not status:
            return {
                "reply": "❌ Please provide the new status."
            }

        order = db.query(Order).filter(
            Order.id == int(order_id)
        ).first()

        if not order:
            return {
                "reply": "❌ Order not found."
            }

        order.status = status
        db.commit()

        return {
            "reply": f"✅ Order {order.id} updated to {order.status}."
        }
# Last month revenue
    if "last month revenue" in msg or "previous month revenue" in msg:

        total = db.execute(text("""
        SELECT SUM(total_amount)
        FROM orders
        WHERE created_at >= DATE('now','start of month','-1 month')
        AND created_at < DATE('now','start of month');
        """)).scalar()

        if total is None:
            total = 0

        return {
            "reply": f"💰 Last Month Revenue : ₹{total}"
        }
        
    if intent.get("intent") == "my_profile":

        user = db.query(User).filter(
            User.id == req.user_id
        ).first()

        if not user:
            return {"reply": "❌ User not found."}

        return {
            "reply": f"""
    👤 My Profile

    🆔 ID : {user.id}
    🙍 Name : {user.name}
    📧 Email : {user.email}
    """
        }



# This month revenue
    if "this month revenue" in msg:

        total = db.execute(text("""
        SELECT SUM(total_amount)
        FROM orders
        WHERE created_at >= DATE('now','start of month');
        """)).scalar()

        if total is None:
            total = 0

        return {
            "reply": f"💰 This Month Revenue : ₹{total}"
        }

# Today's orders count
    if "today orders" in msg:
        count = db.execute(text("""
        SELECT COUNT(*)
        FROM orders
        WHERE DATE(created_at)=DATE('now');
        """)).scalar()

        return {
            "reply": f"📦 Today's Orders : {count}"
        }

# Yesterday orders
    if "yesterday orders" in msg:

        count = db.execute(text("""
        SELECT COUNT(*)
        FROM orders
        WHERE DATE(created_at)=DATE('now','-1 day');
        """)).scalar()

        return {
            "reply": f"📦 Yesterday Orders : {count}"
        }
        
    if intent.get("intent") == "recommend_food":

        last_order = (
            db.query(Order)
            .filter(Order.user_id == req.user_id)
            .order_by(Order.created_at.desc())
            .first()
        )

        if not last_order:
            return {
                "reply": "😊 You haven't placed any orders yet. Try our popular categories like Fast Food, Italian or Desserts."
            }

        order_items = (
            db.query(OrderItem, FoodItem)
            .join(FoodItem, OrderItem.food_id == FoodItem.id)
            .filter(OrderItem.order_id == last_order.id)
            .all()
        )

        if not order_items:
            return {
                "reply": "❌ No recommendations found."
            }

        first_food = order_items[0][1]
        category = first_food.category

        foods = (
            db.query(FoodItem)
            .filter(
                FoodItem.category == category,
                FoodItem.id != first_food.id
            )
            .limit(3)
            .all()
        )

        if not foods:
            return {
                "reply": f"😊 You usually order {category}. Currently no more recommendations are available."
            }

        data = []

        for food in foods:

            data.append({
                "food_name": food.name,
                "price": food.price
            })

        return {
            "reply": f"🍽️ Based on your previous {category} orders, you may also like:",
            "data": data
        }
        
    if intent.get("intent") == "unknown":

        try:

            sql = generate_sql(msg)

            sql = sql.replace(
                "CURRENT_USER_ID",
                str(req.user_id)
            )

            result = db.execute(text(sql))

            if sql.strip().upper().startswith("SELECT"):

                rows = result.fetchall()

                if len(rows) == 0:
                    return {
                        "reply": "❌ No data found."
                    }

                answer = format_answer(msg, rows)

                return {
                    "reply": answer
                }

# UPDATE / INSERT / DELETE query
            else:

                db.commit()

                return {
                    "reply": "✅ Operation completed successfully."
                }

        except Exception as e:

            print(e)

            return {
                "reply": "❌ I couldn't find any matching information."
            }