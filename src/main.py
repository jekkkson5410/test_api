# raw_name_1 = "ИВАН"
# raw_name_2 = "мария"
# raw_name_3 = "пЕТР"
#
# formatted_name_1 = raw_name_1.capitalize()
# formatted_name_2 = raw_name_2.capitalize()
# formatted_name_3 = raw_name_3.capitalize()
#
# print(formatted_name_1)
# print(formatted_name_2)
# print(formatted_name_3)
# goods={'name':'notebook','price':50000,'quantity':5}
# goods['quantity']=10
# print(goods.keys())
# print(goods.values())
# user={5:{'name':'Yuri','email':'proseco@yandex.ru'}}
# goods={'Ноутбук':{'price':10000,'category':'device'}}
# visitors=set()
# user[1] = {
#     "name": "Иван",
#     "email": "ivan@test.com"
# }
# print("Пользователь добавлен:", user[1])
# if 'Ноутбук' in goods:
#     notebook=goods['Ноутбук']
#     price=notebook['price']
#     print(f'Цена товара {notebook} : {price}')
# else:
#     print('Такого товара нет')
# visitors.add('user_123')
# print(f'Посетитель "user_123" ,был на сайте: {'user_123' in visitors}')
# from enum import unique

# from SFMshop.src.utils.order_processor import calculate_order_total
# def calculate_order_total(price, quantity, discount):
#     total=(price * quantity) * (1 - discount)
#     return total
#
# def check_stock_availability(stock_quantity, required_quantity):
#     return stock_quantity >= required_quantity
#
# def format_order_info(order_id, total):
#     return f'Заказ номер: #{order_id},Сумма: {total}'
#
# check=check_stock_availability(10,3)
# print(f'Товар доступен: {check}')
# if check:
#     calc_ord = calculate_order_total(1000, 3, 0.1)
#     order_info = format_order_info(1, calc_ord)
#     print(f"Информация о заказе: {order_info}")
# with open("data/products.txt", "r") as file:
#     lines = file.readlines()
#
# # Обработка товаров и запись в новый файл
# with open("data/products_with_prices.txt", "w") as file:
#     for line in lines:
#         product = line.strip()  # Удаляем символ переноса строки
#         product_with_price = product + " - 1000 руб.\n"
#         file.write(product_with_price)

# try:
#     total = 0
#     count = 0
#     with open('data/orders.txt','r',encoding='utf-8') as file:
#         lines=file.readlines()
#     with open('data/processed_orders.txt','w',encoding='utf-8') as file:
#         for line in lines:
#             result=line.strip().split(':')
#             if result[2]=='новый':
#                 count+=1
#                 total+=int(result[1])
#         file.write(f"Обработано заказов: {count}\nОбщая сумма: {total}руб.")
# except FileNotFoundError:
#     print("Файл data/orders.txt не найден")

# from utils.calculations import calculate_discount
# result=calculate_discount(1000,0.1)
# result_2=calculate_discount(500,0.15)
#
# print(f'Скидка для товара 1:{result}')
# print(f'Скидка для товара 2:{result}')
# from utils.calculations import *
# from utils.validators import *
#
#
# valid_age=validate_age(20)
# valid_email=validate_email("ivan@test.com")
#
# if valid_age and valid_email:
#     print(f'Возраст валиден: {valid_age}')
#     print(f'Email валиден: {valid_email}')
#     discount=calculate_discount(1000,0.1)
#     delivery=calculate_delivery(5)
#     final_price=calculate_final_price(1000,discount,delivery)
#     print(f'Итоговая стоимость заказа: {final_price} руб.')
# else:
#     print(f'Один из параметров не прошел проверку')
# from datetime import date,datetime,timedelta
# current_time=datetime.now()
# formatted=current_time.strftime("%Y-%m-%d %H:%M:%S")
# order_date=datetime(2024,1,15,10,0,0)
# delivery_date=datetime(2024,1,18,10,0,0)
# difference=delivery_date-order_date
# print(formatted)
# print(order_date)
# print(delivery_date)
# print(difference.days)
# from datetime import datetime,timedelta
#
#
#
# def calculate_delivery_date(order_date, delivery_days):
#     return f'Дата доставки: {order_date + timedelta(days=delivery_days)}'
#
#
# def log_order_creation(order_id, order_time):
#     new_order_time=order_time.strftime("%Y-%m-%d %H:%M:%S")
#     return f'Заказ#{order_id},Создан: {new_order_time}'
#
# order_date=datetime(2024,1,15,10,00,00)
# delivery=calculate_delivery_date(order_date,3)
# log=log_order_creation(123,order_time=datetime.now())
#
# print(delivery)
# print(log)
#
#
# import re
# def validate_email_regex(email):
#     pattern=r".+@.+\..+"
#     return f'Email валиден: {re.match(pattern,email) is not None}'
#
#
# def validate_phone_regex(phone):
#     pattern=r"\+7[\s\d-]+"
#     return f'Телефон валиден: {re.match(pattern,phone) is not None}'
#
#
# def clean_input(text):
#     return f'Очищенный текст: {re.sub(r"[^\w\s.,?-]","", text)}'
#
# def extract_email_from_text(text):
#     pattern=re.search(r"\S+@\S+\.\S+",text)
#     return f'Извлеченный email: {pattern.group()}'
#
#
# valid_email=validate_email_regex("ivan@test.com")
# print(valid_email)
# valid_phone=validate_phone_regex('+7 999 123-45-67')
# print(valid_phone)
# clean_text=clean_input("Заказ #123!!! Сумма: 5000 руб.")
# print(clean_text)
# email_from_text=extract_email_from_text("Свяжитесь с нами: support@example.com для помощи")
# print(email_from_text)
# price_1 = 500
# price_2 = 1500
# price_3 = 800
# price_4 = 2000
# price_5 = 1200
#
# count = 0
#
# max_price = 0
# max_price_product = 0
#
# print("Товары с ценой больше 1000:")
#
# for product_number in range(1, 6):
#     if product_number == 1:
#         price = price_1
#     elif product_number == 2:
#         price = price_2
#     elif product_number == 3:
#         price = price_3
#     elif product_number == 4:
#         price = price_4
#     else:
#         price = price_5
#
#     if price > 1000:
#         print("Товар", product_number, ":", price, "руб.")
#         count = count + 1
#
#     if price > max_price:
#         max_price = price
#         max_price_product = product_number
#
# print("Количество товаров с ценой больше 1000:", count)
# print("Товар с максимальной ценой: Товар", max_price_product, ", цена", max_price, "руб.")
# name_1 = "  ИВАН  "
# name_2 = "мария"
# name_3 = "  пЕТР  "
# name_4 = "АННА"
# name_5 = "  олег  "
#
#
#
# for product_number in range(1, 6):
#     if product_number == 1:
#         name=name_1.strip().capitalize()
#         print(name)
#     elif product_number == 2:
#         name=name_2.strip().capitalize()
#         print(name)
#     elif product_number == 3:
#         name=name_3.strip().capitalize()
#         print(name)
#     elif product_number == 4:
#         name=name_4.strip().capitalize()
#         print(name)
#     else:
#         name=name_5.strip().capitalize()
#         print(name)
# order_1_price = 2000.0
# order_1_quantity = 2
# order_1_discount = 0.15
#
# # Заказ 2: без скидки
# order_2_price = 3000.0
# order_2_quantity = 1
# order_2_discount = 0.0
#
# # Заказ 3: с большой суммой
# order_3_price = 5000.0
# order_3_quantity = 3
# order_3_discount = 0.2
#
# # Обработка заказа 1
# subtotal_1 = order_1_price * order_1_quantity
# discount_amount_1 = subtotal_1 * order_1_discount
# final_price_1 = round(subtotal_1 - discount_amount_1, 2)
#
# print("Заказ 1:")
# print(f"Исходная цена: {subtotal_1}руб.")
# print(f'Размер скидки: {discount_amount_1}руб.')
# print(f"Итоговая стоимость: {final_price_1}руб.")
# print()
#
# # Обработка заказа 2
# subtotal_2 = order_2_price * order_2_quantity
# discount_amount_2 = subtotal_2 * order_2_discount
# final_price_2 = round(subtotal_2 - discount_amount_2, 2)
#
# print("Заказ 2:")
# print(f"Исходная цена: {subtotal_2}руб.")
# print(f'Размер скидки: {discount_amount_2}руб.')
# print(f"Итоговая стоимость: {final_price_2}руб.")
# print()
#
# # Обработка заказа 3
# subtotal_3 = order_3_price * order_3_quantity
# discount_amount_3 = subtotal_3 * order_3_discount
# final_price_3 = round(subtotal_3 - discount_amount_3, 2)
#
# print("Заказ 3:")
# print(f"Исходная цена: {subtotal_3}руб.")
# print(f'Размер скидки: {discount_amount_3}руб.')
# print(f"Итоговая стоимость: {final_price_3}руб.")
# print()

# BASE_DISCOUNT = 0.1
# BASE_DELIVERY_COST = 100
#
#
# def calculate_order_price(price, quantity):
#     subtotal = price * quantity
#     discount = subtotal * BASE_DISCOUNT
#     return subtotal - discount + BASE_DELIVERY_COST
#
# def update_discount(new_discount):
#     global BASE_DISCOUNT
#     BASE_DISCOUNT = new_discount
#     return BASE_DISCOUNT
#
# order_price=calculate_order_price(1000,2)
# print(f'Стоимость заказа (скидка 10%): {order_price}')
# new_b_discount=update_discount(0.15)
# order_price_1=calculate_order_price(1000,2)
# print(f'Стоимость заказа (скидка 15%): {order_price_1}')

# order_number=int(input())
# orders={}
# orders[1]=(55.7758,37.6173)
# orders[2]=(59.9343,30.3351)
# print(f'Координаты заказа 1: {orders[1]}')
# longitude,latitude=orders[1]
# print(f'Широта: {longitude}')
# print(f'Долгота: {latitude}')
# if order_number not in orders.keys():
#     print(f'Координаты заказа {order_number}: Заказ не найден')
#
# else:
#     print(f'Координаты заказа {order_number}: orders[order_number]')
# #

# users={}
# products={}
# unique_visitor=set()
# users[1]={'name':'Иван','email':'ivan@test.com'}
# print(f'Пользователь добавлен: {users[1]}')
# products['Ноутбук']= {'price':10000,'category':'device'}
# if "Ноутбук" in products:
#     laptop = products["Ноутбук"]
#     price = laptop["price"]
#     print("Цена товара 'Ноутбук':", price, "руб.")
# else:
#     print("Товар не найден")
#
# unique_visitor.add('user_123')
# visited_user='user_123' in unique_visitor
# print("Посетитель 'user_123' был на сайте:", visited_user)
# def load_orders_from_file(filename):
#     try:
#         with open(filename,'r',encoding='utf-8') as file:
#             lines=file.readlines()
#         orders=[]
#         for line in lines:
#             orders.append(line.strip())
#         return orders
#     except FileNotFoundError:
#         print(f'Файл {filename} не найден')
#
#
# def calculate_order_total(price, discount_rate):
#     order_total=price * (1 - discount_rate)
#     return round(order_total,2)
#
# def get_discount_by_total(total):
#     if total <= 0:
#         return 0
#     elif total >= 10000:
#         discount=0.15
#     elif total >=5000:
#         discount=0.10
#     else:
#         discount = 0.05
#     return discount
#
#
# def process_orders(orders_data):
#     order_data=[]
#     for order in orders_data:
#         try:
#             proc_ord=order.split(':')
#             if len(proc_ord)==4:
#                 total=get_discount_by_total(int(proc_ord[1]))
#                 calc_order=calculate_order_total(int(proc_ord[1]),total)
#                 order_data.append({'id':proc_ord[0],
#                 'total':calc_order,
#                 'status':proc_ord[2],
#                 'user':proc_ord[3]})
#         except FileNotFoundError:
#              print(f'Неверное количество элементов')
#     return order_data
# def analyze_orders(processed_orders):
#     statistic={
#         "total_orders": len(processed_orders),
#         "total_sum": 0,
#         "by_status": {},
#         "unique_users": set()
#     }
#     for order in processed_orders:
#         statistic["total_sum"]+= order["total"]
#         status = order["status"]
#         if status in statistic["by_status"]:
#             statistic["by_status"][status]+= 1
#         else:
#             statistic["by_status"][status] = 1
#         statistic["unique_users"].add(order["user"])
#
#     statistic["unique_users"] = list(statistic["unique_users"])
#     return statistic
# from utils.order_processor import process_order_file
# process_order_file("data/orders.txt", "data/processed_orders_report.txt")
# #
# orders=load_orders_from_file('data/orders.txt')
# pr_ord=process_orders(orders)
# analyze=analyze_orders(pr_ord)
# print(analyze)
# #
# from models.product import Product
# from models.user import User
# from models.order import Order
# user=User("Иван Иванов", "ivan@test.com")
# laptop=Product( "Ноутбук",50000,1)
# mouse=Product( "Мышь",1500,2)
# order=Order(user,[laptop,mouse])
# total_price=order.calculate_total()
# info=user.get_info()
# print(info)
# print(total_price)
# from models.payment import CardPayment,PayPalPayment,Payment
# payment_list=[CardPayment(1000,'1083105410532627'),PayPalPayment(500,'vanya123@hr.ru')]
# for payment in payment_list:
#     print(payment.process_payment())
# def divide(a,b):
#     try:
#         result=a/b
#     except ZeroDivisionError:
#         print(f'Ошибка:деление на ноль!')
#         return None
#     except TypeError:
#         print(f'Ошибка: неверный тип данных')
#         return None
#     else:
#         return result
#
# # Тестирование
# print("Результат:", divide(10, 2))
# print(divide(10, 0))
# # print(divide("10", 2))

# try:
#     product = Product("Ноутбук",-1000, 3)
# except ValidationError as e:
#     print(f'Ошибка валидации: {e}')
#
# try:
#     product = Product("Ноутбук", 30000, 5)
#     product.sell(1200)
# except BusinessLogicError as e:
#     print("Ошибка бизнес-логики:", e)
#
# try:
#     order = Order("Иван", [])
# except BusinessLogicError as e:
#     print("Ошибка бизнес-логики:", e)
from models.product import Product
from models.order import Order
from models.user import User
from models.payment import Payment,CardPayment,PayPalPayment
from SFMshop.src.models.exceptions import ValidationError,SFMShopException
def process_order_system():
    user=User('Иван',"ivan@test.com")

    product1 = Product("Ноутбук", 50000, 2)
    product2 = Product("Мышь", 1500, 3)

    order = Order(user, [product1, product2])

    total = order.calculate_total()

    print("Общая стоимость заказа:", total)
    payments = [
        CardPayment(1000, "1234 5678 9012 3456"),
        PayPalPayment(2000, "test@paypal.com")
    ]
    for payment in payments:
        print(payment.process_payment())
    sorted_products = sorted([product1, product2])
    for product in sorted_products:
        print(product)

    try:
        product1.set_price(-1000)
    except ValidationError as e:
        print("Ошибка валидации:", e)

if __name__ == "__main__":
    process_order_system()