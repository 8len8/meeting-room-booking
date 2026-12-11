import sys
from modules.database import Database
from modules.service import BookingService
from modules import menu_ui

def main():
    db = Database()
    if not db.connect():
        print("Критическая ошибка: не удалось подключиться к базе данных.")
        sys.exit(1)

    service = BookingService(db)

    while True:
        menu_ui.print_header()
        choice = menu_ui.show_menu()

        if choice == '1':
            menu_ui.create_room_ui(service)
        elif choice == '2':
            menu_ui.show_rooms_ui(service)
        elif choice == '3':
            menu_ui.book_room_ui(service)
        elif choice == '4':
            menu_ui.show_schedule_ui(service)
        elif choice == '5':
            menu_ui.export_schedule_ui(service)
        elif choice == '6':
            menu_ui.update_booking_ui(service)
        elif choice == '7':
            menu_ui.cancel_booking_ui(service)
        elif choice == '8':
            menu_ui.import_rooms_ui(service)
        elif choice == '0':
            print("Завершение работы...")
            break
        else:
            print("❌ Неверный пункт меню. Попробуйте снова.")

    db.disconnect()

if __name__ == "__main__":
    main()