# Данные исполнителя
fio_student = "Марков-Троицкий Кирилл Олегович"
group_code = "52501"

# Описание объекта строительства
project_name = 'БЦ "Невская Ратуша"'
floors = 9
height = 42
is_residential = False
construction_year = 2013

# Переводим булево значение в текст
object_type = "Жилой" if is_residential else "Нежилой"

# Выводим паспорт объекта на экран
print("=== ПАСПОРТ СТРОИТЕЛЬНОГО ОБЪЕКТА ===")
print(f"Составитель: {fio_student}")
print(f"Группа: {group_code}")
print()
print(f"Объект: {project_name}")
print(f"Этажность: {floors} этажей")
print(f"Высота: {height} м")
print(f"Тип: {object_type}")
print(f"Год постройки: {construction_year}")

# Адрес объекта:
# г. Санкт-Петербург, Дегтярный переулок, д. 11Б
# Причина выбора:
# современный деловой комплекс с узнаваемой архитектурой и большим потоком посетителей
