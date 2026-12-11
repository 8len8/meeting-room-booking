from modules.database import Database
from modules.models import Room, Booking
from datetime import datetime

class BookingService:
    def __init__(self, db: Database):
        self.db = db

    def add_room(self, name, capacity, equipment):
        """Добавление новой комнаты"""
        query = "INSERT INTO rooms (name, capacity, equipment) VALUES (%s, %s, %s);"
        return self.db.execute_query(query, (name, capacity, equipment))

    def get_all_rooms(self):
        """Получение списка всех комнат"""
        query = "SELECT id, name, capacity, equipment FROM rooms ORDER BY id;"
        rows = self.db.fetch_all(query)
        return [Room(name=r[1], capacity=r[2], equipment=r[3], id=r[0]) for r in rows]

    def is_time_overlapping(self, room_id, booking_date, start_time, end_time, exclude_booking_id=None):
        """
        Проверка пересечения времени.
        Возвращает True, если время занято.
        """
        query = """
            SELECT id FROM bookings 
            WHERE room_id = %s AND booking_date = %s 
              AND (start_time < %s AND end_time > %s)
        """
        params = [room_id, booking_date, end_time, start_time]
        
        if exclude_booking_id:
            query += " AND id != %s"
            params.append(exclude_booking_id)
            
        rows = self.db.fetch_all(query, tuple(params))
        return len(rows) > 0

    def create_booking(self, room_id, user_name, booking_date, start_time, end_time, purpose):
        """Создание бронирования с проверкой времени"""
        # Проверка конец позже начала
        if end_time <= start_time:
            return False, "Ошибка: время окончания должно быть позже времени начала."

        # Проверка наложения
        if self.is_time_overlapping(room_id, booking_date, start_time, end_time):
            return False, "Ошибка: это время уже занято другой бронью."

        query = """
            INSERT INTO bookings (room_id, user_name, booking_date, start_time, end_time, purpose)
            VALUES (%s, %s, %s, %s, %s, %s);
        """
        params = (room_id, user_name, booking_date, start_time, end_time, purpose)
        
        if self.db.execute_query(query, params):
            return True, "Бронирование успешно создано!"
        return False, "Ошибка при сохранении в базу данных."

    def get_schedule(self, room_id, booking_date):
        """Получение расписания комнаты на дату"""
        query = """
            SELECT user_name, start_time, end_time, purpose 
            FROM bookings 
            WHERE room_id = %s AND booking_date = %s 
            ORDER BY start_time;
        """
        return self.db.fetch_all(query, (room_id, booking_date))
        


            def cancel_booking(self, booking_id):
        """Отмена (удаление) брони по ID"""
        query = "DELETE FROM bookings WHERE id = %s;"
        if self.db.execute_query(query, (booking_id,)):
            return True, "✅ Бронирование успешно отменено."
        return False, "❌ Ошибка при отмене (возможно, бронь не найдена)."

    def update_booking(self, booking_id, user_name, booking_date, start_time, end_time, purpose):
        """Изменение существующей брони"""
        # Проверка: конец позже начала
        if end_time <= start_time:
            return False, "Ошибка: время окончания должно быть позже времени начала."

        # Получаем room_id текущей брони для проверки пересечений
        query_find = "SELECT room_id FROM bookings WHERE id = %s;"
        result = self.db.fetch_all(query_find, (booking_id,))
        if not result:
            return False, "Ошибка: бронь с таким ID не найдена."
        
        room_id = result[0][0]

        # Проверка пересечений (исключая саму себя)
        if self.is_time_overlapping(room_id, booking_date, start_time, end_time, exclude_booking_id=booking_id):
            return False, "Ошибка: это время уже занято другой бронью."

        query = """
            UPDATE bookings 
            SET user_name = %s, booking_date = %s, start_time = %s, end_time = %s, purpose = %s
            WHERE id = %s;
        """
        params = (user_name, booking_date, start_time, end_time, purpose, booking_id)
        
        if self.db.execute_query(query, params):
            return True, "✅ Бронирование успешно изменено."
        return False, "❌ Ошибка при изменении."

    def get_all_bookings(self):
        """Получить список всех броней (для выбора ID при изменении/удалении)"""
        query = """
            SELECT b.id, r.name, b.user_name, b.booking_date, b.start_time, b.end_time 
            FROM bookings b JOIN rooms r ON b.room_id = r.id 
            ORDER BY b.booking_date, b.start_time;
        """
        return self.db.fetch_all(query)