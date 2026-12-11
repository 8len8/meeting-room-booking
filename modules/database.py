import os
import psycopg2
from psycopg2 import Error
from dotenv import load_dotenv

load_dotenv()

class Database:
    def __init__(self):
        self.connection = None

    def connect(self):
        try:
            self.connection = psycopg2.connect(
                host=os.getenv('DB_HOST'),
                port=os.getenv('DB_PORT'),
                dbname=os.getenv('DB_NAME'),
                user=os.getenv('DB_USER'),
                password=os.getenv('DB_PASSWORD')
            )
            print("Успешное подключение к PostgreSQL ✅ ")
            return True
        except Error as e:
            print(f" Ошибка подключения к БД: {e} ❌")
            return False

    def disconnect(self):
        if self.connection:
            self.connection.close()
            print("Отключено от БД")

    def execute_query(self, query, params=None):
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(query, params)
                self.connection.commit()
                return True
        except Error as e:
            print(f"Ошибка выполнения запроса: {e} ❌ ")
            self.connection.rollback()
            return False

    def fetch_all(self, query, params=None):
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(query, params)
                return cursor.fetchall()
        except Error as e:
            print(f"Ошибка чтения данных: {e} ❌ ")
            return []