# def get_user_order_history(conn, user_id):
#     with conn.cursor() as cursor:
#         cursor.execute("""SELECT
#             orders.id,
#             orders.created_at,
#             products.name,
#             order_items.quantity,
#         FROM orders
#         INNER JOIN order_items ON orders.id = order_items.order_id,
#         INNER JOIN products ON order_items.product_id = products.id,
#         WHERE orders.user_id = %s,
#         ORDER BY created_at DESC
#         """,(user_id,))
#         result=cursor.fetchall()
#     return result
# def get_order_statistics(conn):
#     with conn.cursor() as cursor:
#         cursor.execute("""
#         SELECT
#             users.id,
#             users.name,
#             COUNT(orders.id),
#             SUM(orders.total)
#         FROM users
#         LEFT JOIN orders ON users.id=orders.user_id
#         GROUP BY user_id,user.name
#         """)
#         result=cursor.fetchall()
#     return result
#
#
#
# def get_top_products(conn, limit=5):
#     with conn.cursor() as cursor:
#         cursor.execute("""
#         SELECT
#             products.name,
#             SUM(order_items.quantity),
#         FROM products
#         INNER JOIN order_items ON products.id=order_items.product_id
#         GROUP BY products.id, products.name
#         ORDER BY total_sold DESC
#         LIMIT %s
#     """, (limit,))
#         results = cursor.fetchall()
#     return results