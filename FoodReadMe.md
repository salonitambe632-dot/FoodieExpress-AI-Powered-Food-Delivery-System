# Foodie Express – AI-Powered Food Delivery Application

Foodie Express is a web-based food delivery application built with **Python, FastAPI, SQLAlchemy, and SQLite**. It provides customer-facing food discovery and ordering workflows, an administrative management interface, and an AI-powered chatbot integrated with the Groq API.

> **Project note:** This project maintains payment method and payment status records.

## Features

### Customer Module
- User registration and login
- Password hashing using `bcrypt`
- JWT token generation after successful login
- Browse restaurants and their food items
- Search restaurants and food items
- Filter food by category and maximum price
- Add food items to the shopping cart
- Update and remove cart items
- Save delivery addresses
- Place orders from cart items
- View order details and previous orders
- Track the latest order status

### Admin / Management Module
The backend exposes management operations for:
- Restaurants: create, view, update, and delete
- Food items: create, view, update, and delete
- Users: view, update, and delete
- Orders: view, update, change status, and delete
- Order items and payment records
- Food categories and order information

The repository includes separate HTML pages for customer and admin workflows. The pages currently uploaded to the repository may be stored at the repository root; the list below groups them by purpose.

### AI Chatbot
The chatbot uses **Groq API with `llama-3.1-8b-instant`**. It combines LLM-based intent detection, application/database operations, and natural-language responses.

Supported chatbot workflows visible in the backend code include:
- Greetings, help, and conversational replies
- Add one or multiple food items to the cart
- View cart contents and total
- Remove an item from the cart
- Recommend food by category
- Suggest items based on a user's previous order category
- Start an order placement conversation by collecting delivery address and payment method
- Retrieve previous orders and latest order status
- Track or cancel a pending order
- Answer selected database questions using LLM-generated SQLite queries
- Provide selected order/revenue summaries, such as today's order count and this/last month's revenue

The chatbot can accept natural-language requests rather than requiring users to know API endpoint names.

## Technology Stack

| Area | Technologies |
|---|---|
| Backend | Python, FastAPI |
| ORM / Database | SQLAlchemy, SQLite |
| Data validation | Pydantic |
| Authentication | JWT (`python-jose`), bcrypt |
| AI integration | Groq API, Llama 3.1 8B Instant |
| Frontend | HTML, CSS, JavaScript |
| API testing / exploration | FastAPI Swagger UI |

## Database Design

The SQLAlchemy models define these tables:

| Table / Model | Purpose |
|---|---|
| `users` | Customer account details |
| `restaurants` | Restaurant information |
| `food_items` | Menu items, prices, categories, and restaurant association |
| `cart` | Customer cart items and quantities |
| `addresses` | Customer delivery addresses |
| `orders` | Order details, totals, delivery status, and selected payment method |
| `order_items` | Food items belonging to an order |
| `payments` | Payment amount and status records associated with an order |

Relationships connect users to orders and addresses, restaurants to food items, orders to order items, and orders to payment records.

## Project Files

The following names reflect the files shared for this project. If you later move them into folders, update this tree to match the final GitHub layout.

```text
FoodieExpress-AI-Powered-Food-Delivery-System/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── model.py
│   ├── schemas.py
│   ├── create_db.py
│   ├── requirements.txt
│
│
├── frontend/
│   │
│   ├── user/
│   │   ├── index.html
│   │   ├── home.html
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── menu.html
│   │   ├── restaurant.html
│   │   ├── cart.html
│   │   ├── add_to_cart.html
│   │   ├── checkout.html
│   │   ├── order.html
│   │   └── order_details.html
│   │
│   ├── admin/
│   │   ├── admin_add.html
│   │   ├── admin_cart.html
│   │   ├── admin_category.html
│   │   ├── admin_food.html
│   │   ├── admin_order.html
│   │   ├── admin_resto.html
│   │   └── admin_user.html
│   │
│   └── css/
│       └── style.css
│
├── README.md
```

## Setup and Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/FoodieExpress-AI-Powered-Food-Delivery-System.git
cd FoodieExpress-AI-Powered-Food-Delivery-System
```

Replace `YOUR_GITHUB_USERNAME` with your GitHub username.

### 2. Create and activate a virtual environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the backend project directory (the same directory from which the backend loads its environment variables).

```env
GROQ_API_KEY=your_groq_api_key
SECRET_KEY=your_long_random_jwt_secret
```

- Get a Groq API key from the Groq Console.
- Use a long, random value for `SECRET_KEY`.
- Never commit `.env` or real API keys to GitHub.
- `.env.example` should contain placeholder values only.

### 5. Create the database

If `create_db.py` is the project's database initialization script, run:

```bash
python create_db.py
```

The SQLAlchemy database configuration uses SQLite with the database URL:

```text
sqlite:///food_delivery.db
```

If your database file already exists or your initialization script uses a different command, follow the project's actual setup.

### 6. Start the FastAPI server

Run this command from the directory containing `main.py`:

```bash
uvicorn main:app --reload
```

The API will normally be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## Environment Variables

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | API key used for Groq-powered chatbot responses |
| `SECRET_KEY` | Secret used to sign JWT tokens |

## Payment Record Clarification

The application stores an order's selected payment method and associated payment amount/status in the database. This is for application-side order/payment record management only. **No real payment gateway integration is included.**

## Security Notes

- Keep `.env` out of version control.
- Do not publish API keys, JWT secrets, personal customer information, or a production database.
- Use a strong random JWT secret.
- Configure CORS with trusted frontend origins before deploying publicly.
- Review and restrict administrative endpoints before production deployment.

## Future Improvements

Possible future enhancements include:
- Integrating a real payment gateway
- Adding role-based authorization for admin-only operations
- Improving input validation and API error handling
- Adding automated tests
- Deploying the frontend and backend
- Adding project screenshots and a demo

## Author

Developed as a full-stack food delivery application project, combining backend API development, database management, frontend pages, authentication, and AI chatbot functionality.
