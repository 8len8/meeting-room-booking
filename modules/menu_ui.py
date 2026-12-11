from datetime import datetime
from modules.service import BookingService
from modules.file_manager import export_schedule_to_csv, import_rooms_from_csv

def print_header():
    print("=" * 50)
    print(" СИСТЕМА БРОНИРОВАНИЯ ПЕРЕГОВОРНЫХ КОМНАТ")
    print(f" Дата: {datetime.now().strftime('%d.%m.%Y %H:%M')}")
    print("=" * 50)

def show_menu():
    print("\nГЛАВНОЕ МЕНЮ:")
    print("1. Создать комнату")
    print("2. Посмотреть все комнаты")
    print("3. Забронировать комнату")
    print("4. Посмотреть расписание комнаты на дату")
    print("5. Экспорт расписания в CSV")
    print("6. Изменить бронирование")
    print("7. Отменить бронирование")
    print("8. Импорт комнат из CSV")
    print("0. Выход")
    return input("\nВыберите действие: ").strip()

def create_room_ui(service: BookingService):
    print("\n--- Создание комнаты ---")
    try:
        name = input("Название комнаты: ").strip()
        if not name: raise ValueError("Название не может быть пустым.")
        
        capacity = int(input("Вместимость (человек): "))
        if capacity <= 0: raise ValueError("Вместимость должна быть больше 0.")
        
        equipment = input("Оборудование: ").strip()
        
        if service.add_room(name, capacity, equipment):
            print("✅ Комната успешно создана!")
        else:
            print("❌ Ошибка при создании (возможно, комната с таким названием уже есть).")
    except ValueError as e:
        print(f"❌ Ошибка ввода: {e}")

def show_rooms_ui(service: BookingService):
    print("\n--- Список комнат ---")
    rooms = service.get_all_rooms()
    if not rooms:
        print("Комнат пока нет.")
        return
    for r in rooms:
        print(f"[{r.id}] {r.name} | Вместимость: {r.capacity} | Оборудование: {r.equipment}")

def book_room_ui(service: BookingService):
    print("\n--- Бронирование ---")
    show_rooms_ui(service)
    if not service.get_all_rooms(): return

    try:
        room_id = int(input("\nID комнаты: "))
        user_name = input("Ваше имя: ").strip()
        date_str = input("Дата (ГГГГ-ММ-ДД): ").strip()
        start_str = input("Время начала (ЧЧ:ММ): ").strip()
        end_str = input("Время окончания (ЧЧ:ММ): ").strip()
        purpose = input("Цель встречи: ").strip()

        booking_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        start_time = datetime.strptime(start_str, "%H:%M").time()
        end_time = datetime.strptime(end_str, "%H:%M").time()

        success, message = service.create_booking(
            room_id, user_name, booking_date, start_time, end_time, purpose
        )
        print(message)
    except ValueError:
        print("❌ Ошибка формата данных. Проверьте дату (ГГГГ-ММ-ДД) и время (ЧЧ:ММ).")

def show_schedule_ui(service: BookingService):
    print("\n--- Просмотр расписания ---")
    show_rooms_ui(service)
    if not service.get_all_rooms(): return

    try:
        room_id = int(input("\nID комнаты: "))
        date_str = input("Дата (ГГГГ-ММ-ДД): ").strip()
        booking_date = datetime.strptime(date_str, "%Y-%m-%d").date()

        schedule = service.get_schedule(room_id, booking_date)
        print(f"\nРасписание на {booking_date}:")
        if not schedule:
            print("На эту дату броней нет.")
        else:
            for row in schedule:
                print(f" {row[1].strftime('%H:%M')} - {row[2].strftime('%H:%M')} | {row[0]} | {row[3]}")
    except ValueError:
        print("❌ Ошибка формата даты.")

def export_schedule_ui(service: BookingService):
    print("\n--- Экспорт расписания ---")
    show_rooms_ui(service)
    if not service.get_all_rooms(): return

    try:
        room_id = int(input("\nID комнаты: "))
        
        rooms = service.get_all_rooms()
        room = next((r for r in rooms if r.id == room_id), None)
        if not room:
            print("❌ Комната с таким ID не найдена.")
            return

        date_str = input("Дата (ГГГГ-ММ-ДД): ").strip()
        booking_date = datetime.strptime(date_str, "%Y-%m-%d").date()

        schedule = service.get_schedule(room_id, booking_date)
        if not schedule:
            print("На эту дату броней нет. Нечего экспортировать.")
            return

        success, msg = export_schedule_to_csv(room.name, booking_date, schedule)
        print(msg)
    except ValueError:
        print("❌ Ошибка формата даты.")

def update_booking_ui(service: BookingService):
    print("\n--- Изменение бронирования ---")
    bookings = service.get_all_bookings()
    if not bookings:
        print("Броней нет.")
        return
    for b in bookings:
        print(f"[{b[0]}] {b[3]} | {b[1]} | {b[4].strftime('%H:%M')}-{b[5].strftime('%H:%M')} | {b[2]}")
    
    try:
        booking_id = int(input("\nID брони для изменения: "))
        user_name = input("Новое имя пользователя: ").strip()
        date_str = input("Новая дата (ГГГГ-ММ-ДД): ").strip()
        start_str = input("Новое время начала (ЧЧ:ММ): ").strip()
        end_str = input("Новое время окончания (ЧЧ:ММ): ").strip()
        purpose = input("Новая цель: ").strip()

        booking_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        start_time = datetime.strptime(start_str, "%H:%M").time()
        end_time = datetime.strptime(end_str, "%H:%M").time()

        success, message = service.update_booking(booking_id, user_name, booking_date, start_time, end_time, purpose)
        print(message)
    except ValueError:
        print("❌ Ошибка формата данных.")

def cancel_booking_ui(service: BookingService):
    print("\n--- Отмена бронирования ---")
    bookings = service.get_all_bookings()
    if not bookings:
        print("Броней нет.")
        return
    for b in bookings:
        print(f"[{b[0]}] {b[3]} | {b[1]} | {b[4].strftime('%H:%M')}-{b[5].strftime('%H:%M')} | {b[2]}")
    
    try:
        booking_id = int(input("\nID брони для отмены: "))
        success, message = service.cancel_booking(booking_id)
        print(message)
    except ValueError:
        print("❌ Ошибка ввода ID.")

def import_rooms_ui(service: BookingService):
    print("\n--- Импорт комнат из CSV ---")
    filepath = input("Введите путь к файлу (например, data/rooms.csv): ").strip()
    
    rooms_data, error = import_rooms_from_csv(filepath)
    if error:
        print(error)
        return
    
    if not rooms_data:
        print("Файл пуст или не содержит данных.")
        return
        
    count = 0
    for room in rooms_data:
        if service.add_room(room['name'], room['capacity'], room['equipment']):
            count += 1
            
    print(f"✅ Успешно импортировано комнат: {count} из {len(rooms_data)}")