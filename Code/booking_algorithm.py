def check_availability(date):
    return date not in ["2025-01-15", "2025-02-10"]

def create_booking(date, paid):
    if not check_availability(date):
        return "Недоступно"
    if not paid:
        return "Платёж отклонён"
    return "Бронирование подтверждено"
