from fastapi import APIRouter

from booking.stores import courses, members

router = APIRouter()


@router.post("/courses/{course_id}/bookings", status_code=201)
def book(course_id: int, member_id: int):
    course = courses().load(course_id)
    course.book(members().load(member_id))
    courses().add_booking(course_id, member_id)
