# E-commerce API — Controller / Service / Repository Architecture

A runnable Python implementation of the uploaded architecture diagram.

## Technology
- FastAPI: HTTP API / controller layer
- Service classes: business rules
- Repository classes: database access
- SQLAlchemy: ORM
- SQLite: local database (`ecommerce.db`)

## Project structure

```text
app/
  main.py
  database.py
  models.py
  schemas.py
  controllers/
    users.py
    products.py
    carts.py
    orders.py
  services/
    users.py
    products.py
    carts.py
    orders.py
  repositories/
    users.py
    products.py
    carts.py
    orders.py
```

## Run on Windows (PowerShell)

```powershell
cd ecommerce_layered_python
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Run on Linux / macOS

```bash
cd ecommerce_layered_python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open:
- API documentation: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

The SQLite database is created automatically on first startup.

## API examples

### Create a user
```bash
curl -X POST http://127.0.0.1:8000/users/ \
  -H "Content-Type: application/json" \
  -d '{"name":"Tanweer","email":"tanweer@example.com"}'
```

### Create a product
```bash
curl -X POST http://127.0.0.1:8000/products/ \
  -H "Content-Type: application/json" \
  -d '{"name":"Keyboard","description":"Mechanical keyboard","price":2499.0,"stock":10}'
```

### Add product to cart
```bash
curl -X POST http://127.0.0.1:8000/carts/items \
  -H "Content-Type: application/json" \
  -d '{"user_id":1,"product_id":1,"quantity":2}'
```

### View cart
```bash
curl http://127.0.0.1:8000/carts/1
```

### Place order from cart
```bash
curl -X POST http://127.0.0.1:8000/orders/checkout/1
```

### List orders for a user
```bash
curl http://127.0.0.1:8000/orders/user/1
```

## Layer responsibilities

1. **Controller:** validates the HTTP boundary, calls a service, and returns a response. It should not contain SQL queries or business rules.
2. **Service:** enforces rules such as unique email, stock availability, and checkout calculations.
3. **Repository:** contains SQLAlchemy queries and persistence operations.
4. **Database:** stores users, products, cart items, orders, and order items.

## Important notes
- This is a learning/demo application, not a production-ready commerce platform.
- Passwords/authentication, payment processing, migrations, concurrency-safe inventory reservation, and automated tests are intentionally not included.
- SQLite is used for easy local setup. You can replace it with PostgreSQL by changing `DATABASE_URL` in `app/database.py`.
