# Исходный прайс материалов
price_table = {
    "Кирпич": 28.0,
    "Цемент": 390.0,
    "Щебень": 1450.0,
    "Песок": 980.0,
    "Арматура": 720.0,
}

# Выводим исходный прайс-лист материалов
print("=== ПРАЙС-ЛИСТ МАТЕРИАЛОВ ===")
print(f"Исходный словарь: {price_table}")

# Добавляем две новые позиции
price_table["Грунтовка"] = 510.0
price_table["Плитка"] = 1680.0

print()
print("После добавления двух материалов:")
print(price_table)

# Изменяем цену песка на 10%
price_table["Песок"] = price_table["Песок"] * 1.10

# Подготавливаем словарь с форматированием
display_prices = {name: f"{price:.2f}" for name, price in price_table.items()}

print()
print("После изменения цены песка на 10%:")
print(display_prices)

# Удаляем одну позицию из прайса
removed_value = price_table.pop("Арматура")
display_prices = {name: f"{price:.2f}" for name, price in price_table.items()}

print()
print(f"Удалённый материал: Арматура ({removed_value:.2f} руб.)")
print(f"Итоговый словарь: {display_prices}")

# Вычисляем среднюю цену
average_value = sum(price_table.values()) / len(price_table)

print(f"Средняя цена материалов: {average_value:.2f} руб.")
