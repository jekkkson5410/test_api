def load_orders_from_file(filename):
    try:
        with open(filename,'r',encoding='utf-8') as file:
            lines=file.readlines()
        orders=[]
        for line in lines:
            orders.append(line.strip())
        return orders
    except FileNotFoundError:
        print(f'Файл {filename} не найден')


def calculate_order_total(price, discount_rate):
    order_total=price * (1 - discount_rate)
    return round(order_total,2)

def get_discount_by_total(total):
    if total <= 0:
        return 0
    elif total >= 10000:
        discount=0.15
    elif total >=5000:
        discount=0.10
    else:
        discount = 0.05
    return discount


def process_orders(orders_data):
    order_data=[]
    for order in orders_data:
        try:
            proc_ord=order.split(':')
            if len(proc_ord)==4:
                total=get_discount_by_total(int(proc_ord[1]))
                calc_order=calculate_order_total(int(proc_ord[1]),total)
                order_data.append({'id':proc_ord[0],
                'total':calc_order,
                'status':proc_ord[2],
                'user':proc_ord[3]})
        except FileNotFoundError:
             print(f'Неверное количество элементов')
    return order_data
def analyze_orders(processed_orders):
    statistic={
        "total_orders": len(processed_orders),
        "total_sum": 0,
        "by_status": {},
        "unique_users": set()
    }
    for order in processed_orders:
        statistic["total_sum"]+= order["total"]
        status = order["status"]
        if status in statistic["by_status"]:
            statistic["by_status"][status]+= 1
        else:
            statistic["by_status"][status] = 1
        statistic["unique_users"].add(order["user"])

    statistic["unique_users"] = list(statistic["unique_users"])
    return statistic


def process_order_file(input_file, output_file):
    orders_data = load_orders_from_file(input_file)

    if not orders_data:
        print("Нет данных для обработки")
        return

    processed_orders = process_orders(orders_data)
    stats = analyze_orders(processed_orders)
    status_lines = []
    for status, count in stats["by_status"].items():
        status_lines.append(status + ": " + str(count))
    status_string = ", ".join(status_lines)

    try:
        with open(output_file, "w",encoding='utf-8') as file:
            file.write(f"Обработано заказов: {stats['total_orders']}\n")
            file.write(f"Общая сумма: {stats['total_sum']} руб.\n")
            file.write(f"По статусам: {status_string}\n")
            file.write(f"Уникальных пользователей: {len(stats['unique_users'])}\n")
        print("Отчет создан:", output_file)
    except Exception as e:
        print("Ошибка при записи файла:", e)