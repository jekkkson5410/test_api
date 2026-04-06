---Создание таблиц---
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    quantity INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    total DECIMAL(10, 2) NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE order_items (
    id SERIAL PRIMARY KEY,
    order_id INTEGER REFERENCES orders(id),
    product_id INTEGER REFERENCES products(id),
    quantity INTEGER NOT NULL,
    price DECIMAL(10, 2) NOT NULL
);

--Тест--
INSERT INTO users (name, email) VALUES
    ('Евгений', 'jeka@test.com'),
    ('Sergey', 'wergey1999@mail.com'),
    ('Vasya', 'vasya@gmail.com');

INSERT INTO products (name, price, quantity) VALUES
    ('Колбаса', 500.00, 10),
    ('Сосиски', 100.00, 20),
    ('Котлеты', 2000.00, 15),
    ('Хлеб', 200.00, 5),
    ('Молоко', 50.00, 12);

INSERT INTO orders (user_id, total) VALUES
    (1, 10000.00),
    (2, 4500.00);

INSERT INTO order_items (order_id, product_id, quantity, price) VALUES
    (1, 1, 1, 50000.00),
    (2, 2, 1, 15000.00),
    (2, 3, 1, 5000.00);