from fastapi.testclient import TestClient
from contextlib import asynccontextmanager
from SFMshop.src.models.product import Product
from SFMshop.src.models.user import User

from SFMshop.src.database.connection import (connect_to_db,get_all_products,delete_prod,create_order_dtb,get_product_by_id,
                                             get_user_by_id,create_new_user)
from fastapi import FastAPI,Request, HTTPException
from pydantic import BaseModel

class OrderCreate(BaseModel):
    user_id: int
    product_id:int
    total: int

class ProductUpdate(BaseModel):
    name: str=None
    price: float=None
    quantity: int=None

class UserCreate(BaseModel):
    name:str
    email:str


@asynccontextmanager
async def lifespan(app: FastAPI):
    # --- STARTUP (код, который был в startup) ---
    # Здесь можно вызвать вашу синхронную функцию
    conn = connect_to_db()  # синхронная функция
    app.state.db = conn
    # -------------------------------------------

    yield  # <-- Здесь FastAPI работает и обрабатывает запросы

    # --- SHUTDOWN (код, который был в shutdown) ---
    if conn:
        conn.close()
    # ---------------------------------------------

app = FastAPI(lifespan=lifespan)


@app.get("/products",
         tags=['Товары'],
         summary='Получить все товары'
         )

def get_products(request: Request ,limit: int = 10, offset: int = 0):
    try:
        products_data = get_all_products(request.app.state.db)

        products = []
        for data in products_data:
            product = Product(data[1], data[2], data[3])  # name, price, quantity
            product.id = data[0]  # id
            products.append(product.__dict__)


        total = len(products)
        paginated_products = products[offset:offset + limit]

        return {
            "total": total,
            "limit": limit,
            "offset": offset,
            "products": paginated_products
        }
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/products/{product_id}",
         tags=['Товары'],
         summary='Получение товара по id')
def get_product(request: Request,product_id: int):

    try:
        prod_id=get_product_by_id(request.app.state.db,product_id)
        if prod_id is None:
            raise HTTPException(status_code=404, detail=f"Товар с id {product_id} не найден")
        product_class = Product(prod_id[1], prod_id[2], prod_id[3])
        product_class.id = prod_id[0]
        return product_class.__dict__

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.put("/products/{product_id}",
         tags=["Товары"],
         summary='Обновление товара'
         )
def update_product(request:Request,product_id: int,product_data:ProductUpdate):
    try:
        products_data = get_all_products(request.app.state.db)
        flag = False
        for data in products_data:
            if data[0] == product_id:
                flag = True
                break

        if not flag:
            raise HTTPException(status_code=404, detail="Товар не найден")

        with request.app.state.db.cursor() as cursor:
            cursor.execute("UPDATE products SET name=%s,price=%s,quantity=%s WHERE id = %s",
                           (product_data.name,product_data.price,product_data.quantity,product_id)
                           )
            request.app.state.db.commit()
        return {"id": product_id, "message": "Товар обновлен"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/products/{product_id}",
            tags=['Товары'],
            summary='Удаление товара по id')
def delete_product(request:Request,product_id: int):
    try:
        products_data = get_all_products(request.app.state.db)
        flag = False
        for data in products_data:
            if data[0] == product_id:
                flag = True
                break

        if not flag:
            raise HTTPException(status_code=404, detail="Товар не найден")
        delete_prod(request.app.state.db,product_id)
        return f'message: "Товар с id: {product_id} удален'
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/orders",status_code=201,
          tags=['Работа с заказами'],
          summary='Создание заказа')
def create_order(request: Request, order: OrderCreate):
    try:
        new_id = create_order_dtb(request.app.state.db, order.user_id, order.total)

        return {
            "id": new_id,
            "user_id": order.user_id,
            "total": order.total,
            "message": "Заказ создан"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/users/{user_id}",
         tags=['Работа с пользователями'],
         summary='Получение пользователя по id')
def get_user(request: Request,user_id: int):
    try:
        my_user=get_user_by_id(request.app.state.db,user_id)
        if my_user is None:
            raise HTTPException(status_code=404, detail=f"Пользователь с id {user_id} не найден")
        user = User(my_user[1], my_user[2])
        user.id = my_user[0]
        return user.__dict__

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/users",status_code=201,
          tags=['Работа с пользователями'],
          summary='Создание нового пользователя')
def create_user(request:Request,user: UserCreate):
    new_user=create_new_user(request.app.state.db,user.name,user.email)
    new_user={
        "id":new_user,
        "name": user.name,
        "email": user.email,
        "message": "Пользователь создан"
    }
    return new_user



def test_api():
    with TestClient(app) as client:
        """Тестирование API"""
        client = TestClient(app)

    # Тест GET /products
        response = client.get("/products")
        assert response.status_code == 200
        print("✅ GET /products: OK")

    # Тест GET /products с пагинацией
        response = client.get("/products?limit=5&offset=0")
        assert response.status_code == 200
        data = response.json()
        assert "total" in data
        assert "products" in data
        print("✅ GET /products с пагинацией: OK")
    #Тест GET /products/{id}
        response = client.get("/products/2")
        assert response.status_code == 200
        print("✅ GET /products/1: OK")

        # Тест GET /products/{id} - не найден
        response = client.get("/products/999")
        assert response.status_code == 404
        print("✅ GET /products/999 (404): OK")
        # # Тест PUT /products/{id}
        response = client.put("/products/1", json={

            "name": "Ноутбук обновленный",
            "price": 45000
        })
        assert response.status_code == 200
        print("✅ PUT /products/1: OK")
        # # Тест DELETE /products/{id}
        response = client.delete("/products/1")
        assert response.status_code == 200
        print("✅ DELETE /products/1: OK")
        # Тест POST /orders
        response = client.post("/orders", json={
            "user_id":1,
            "product_id": 3,
            "total": 101010
        })
        assert response.status_code == 201
        print("✅ POST /orders: OK")
        # Тест GET /users/{id}
        response = client.get("/users/2")
        assert response.status_code == 200
        print("✅ GET /users/2: OK")
        # Тест POST /users
        response = client.post("/users", json={
            "name": 'JOHN',
            "email": "abc13@mail.ru"
        })
        assert response.status_code == 201
        print("✅ POST /users: OK")

if __name__ == "__main__":
    test_api()
