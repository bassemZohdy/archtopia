from booking.model import Course


class CourseStore:
    def __init__(self, connection):
        self.connection = connection

    def load(self, course_id: int) -> Course:
        title, places = self.connection.execute(
            "SELECT title, places FROM courses WHERE id = %s", (course_id,)).fetchone()
        rows = self.connection.execute(
            "SELECT member_id FROM bookings WHERE course_id = %s", (course_id,)).fetchall()
        return Course(course_id, title, places, [row[0] for row in rows])

    def add_booking(self, course_id: int, member_id: int) -> None:
        self.connection.execute(
            "INSERT INTO bookings (course_id, member_id) VALUES (%s, %s)", (course_id, member_id))
        self.connection.commit()
