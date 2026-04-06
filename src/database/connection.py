import psycopg2
from psycopg2 import Error

def connect_to_db():
    try:
        return psycopg2.connect(
            host="localhost",
            database="sfmshop",
            user="postgres",
            password=3224
        )
    except Error as e:
        print(f"Ошибка подключения к БД: {e}")
        return None

def get_user_by_id(conn, user_id):
    try:
        with conn.cursor() as cursor:
            cursor.execute(
            "SELECT * FROM users WHERE id= %s",(user_id,)
        )
            user = cursor.fetchone()
            return user

    except Error as e:
        print(f"Ошибка при получении пользователя: {e}")
        return None
def delete_order(conn,order_id):
    try:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM orders WHERE orders.id=%s",
            (order_id,)
            )
            del_string = cursor.fetchall()
            conn.commit()
            return len(del_string)
    except Error as e:
        print(f"Ошибка при удалении заказа: {e}")
        return 0
def get_all_products(conn):
    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM products")
        products=cursor.fetchall()
    return products

def create_new_user(conn,name,email):
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO users (name, email) VALUES (%s, %s) RETURNING id",
                (name, email)
            )
            new_id = cursor.fetchone()[0]
            conn.commit()
            return new_id
    except Error as e:

        print(f'Ошибка при создании пользователя {e}')



def add_product(conn,name, price, quantity):
    with conn.cursor() as cursor:
        cursor.execute(
        "INSERT INTO products (name,price, quantity) VALUES (%s, %s, %s)",
        (name,price,quantity)
    )
        conn.commit()
    print(f"Товар добавлен: {name}, {price}, {quantity}")
def delete_prod(conn,product_id):
    try:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM products WHERE products.id=%s",
            (product_id,)
            )
            conn.commit()

    except Error as e:
        print(f"Ошибка при удалении товара: {e}")
        return 0
def update_product_price(conn, product_id, new_price):
    with conn.cursor() as cursor:
        cursor.execute("UPDATE products SET price=%s WHERE id = %s",
                   (product_id,new_price)
                   )
        conn.commit()
    print(f"Цена обновлена: {new_price}")

def create_order_dtb(conn, user_id, total):
    try:
        with conn.cursor() as cursor:
            cursor.execute(
            "INSERT INTO orders (user_id, total) VALUES (%s, %s) RETURNING id",
            (user_id, total)
            )
            new_id = cursor.fetchone()[0]
            conn.commit()
        return new_id
    except Error as e:
        print(f'Ошибка при создании заказа {e}')
def get_user_orders(conn, user_id):
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM orders WHERE id= %s", (user_id,)
            )
            orders = cursor.fetchall()
        return orders
    except Error as e:
        print(f"Ошибка при получении пользователя: {e}")
        return []
def get_product_by_id(conn,product_id):
    with conn.cursor() as cursor:
        cursor.execute(
                "SELECT * FROM products WHERE id= %s", (product_id,)
            )
        product = cursor.fetchone()
        return product