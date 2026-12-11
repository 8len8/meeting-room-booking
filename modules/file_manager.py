import csv
import os

def export_schedule_to_csv(room_name, booking_date, schedule_data):
    """Экспорт расписания в CSV файл в папку reports/"""
    if not os.path.exists("reports"):
        os.makedirs("reports")
        
    filename = f"reports/schedule_{room_name}_{booking_date}.csv"
    
    try:
        with open(filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file, delimiter=';')
            writer.writerow(["Комната", "Дата", "Начало", "Конец", "Пользователь", "Цель"])
            
            for row in schedule_data:
                writer.writerow([
                    room_name, 
                    booking_date, 
                    row[1].strftime('%H:%M'), 
                    row[2].strftime('%H:%M'), 
                    row[0], 
                    row[3]
                ])
        return True, f"✅ Экспорт выполнен успешно: {filename}"
    except Exception as e:
        return False, f"❌ Ошибка при экспорте: {e}"




        def import_rooms_from_csv(filepath):
    """Читает CSV с комнатами и возвращает список словарей"""
    rooms = []
    try:
        with open(filepath, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file, delimiter=';')
            for row in reader:
                rooms.append({
                    "name": row.get("name", "").strip(),
                    "capacity": int(row.get("capacity", 0)),
                    "equipment": row.get("equipment", "").strip()
                })
        return rooms, None
    except FileNotFoundError:
        return None, f"❌ Файл {filepath} не найден."
    except Exception as e:
        return None, f"❌ Ошибка чтения файла: {e}"