from storage import save_booking


def create_booking(request):
    booking = {"room": request["room"], "day": request["day"], "guest": request["guest"]}
    save_booking(booking)
    return booking


def cancel_booking(booking_id):
    raise NotImplementedError("later")
