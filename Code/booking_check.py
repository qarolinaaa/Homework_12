def process_payment(amount):
    return amount >= 100

def booking_flow(date, amount):
    if not process_payment(amount):
        return "Ошибка платежа"
    if date == "2025-02-10":
        return "Площадка занята"
    return "Бронирование успешно"

print(booking_flow("2025-02-11", 150))
