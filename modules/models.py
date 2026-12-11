from dataclasses import dataclass
from datetime import date, time

@dataclass
class Room:
    """Класс переговорной комнаты"""
    name: str
    capacity: int
    equipment: str
    id: int = None

@dataclass
class Booking:
    """Класс бронирования"""
    room_id: int
    user_name: str
    booking_date: date
    start_time: time
    end_time: time
    purpose: str
    id: int = None

