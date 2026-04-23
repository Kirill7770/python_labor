# Исходные остатки материалов на складе
warehouse = {
    "Кирпич": {"quantity": 3200, "price": 28.00, "min_quantity": 1500},
    "Цемент": {"quantity": 140, "price": 390.00, "min_quantity": 90},
    "Щебень": {"quantity": 12, "price": 1450.00, "min_quantity": 20},
    "Грунтовка": {"quantity": 34, "price": 510.00, "min_quantity": 18},
    "Плитка": {"quantity": 16, "price": 1680.00, "min_quantity": 24},
}

# Выводим шапку таблицы склада
print("=" * 70)
print("СИСТЕМА УЧЁТА СКЛАДА")
print("=" * 70)
print()
print("Материал | Кол-во | Цена | Мин. | Стоимость")
print("-" * 70)

# Переменные для итогов
total_sum = 0
critical_positions = []
top_material = ""
top_cost = 0

# Проходим по всем материалам на складе
for stock_name, stock_data in warehouse.items():
    qty_value = stock_data["quantity"]
    price_value = stock_data["price"]
    minimum_qty = stock_data["min_quantity"]
    stock_cost = qty_value * price_value

    total_sum += stock_cost

    # Ищем самый дорогой материал по общей стоимости
    if stock_cost > top_cost:
        top_cost = stock_cost
        top_material = stock_name

    status_mark = ""
    # Проверяем, не стал ли остаток критическим
    if qty_value < minimum_qty:
        status_mark = "  CRITICAL"
        critical_positions.append(f"{stock_name}: {qty_value} < {minimum_qty}")

    print(
        f"{stock_name} | {qty_value} | {price_value:.2f} | "
        f"{minimum_qty} | {stock_cost:.2f}{status_mark}"
    )

print("=" * 70)
print(f"ОБЩАЯ СТОИМОСТЬ: {total_sum:.2f} руб")
print(
    f"Самый дорогой: {top_material} "
    f"({top_cost:.2f} руб)"
)
print()
print(f"КРИТИЧЕСКИЕ ОСТАТКИ ({len(critical_positions)}):")

# Показываем список материалов с критическим остатком
if critical_positions:
    for stock_name in critical_positions:
        print(f"- {stock_name}")
else:
    print("Нет критических остатков")

print()
print("=== ВЫДАЧА МАТЕРИАЛА ===")

# Задаём, что будем выдавать со склада
material_to_issue = "Цемент"
amount_to_issue = 45

# Проверяем наличие позиции и возможность выдачи со склада
if material_to_issue in warehouse:
    current_stock = warehouse[material_to_issue]["quantity"]

    if current_stock >= amount_to_issue:
        warehouse[material_to_issue]["quantity"] -= amount_to_issue
        print(f"Выдано {amount_to_issue} единиц: '{material_to_issue}'")
        print(
            f"Остаток: {current_stock} -> "
            f"{warehouse[material_to_issue]['quantity']}"
        )
    else:
        print("Недостаточно материала на складе")
else:
    print("Материал не найден")
