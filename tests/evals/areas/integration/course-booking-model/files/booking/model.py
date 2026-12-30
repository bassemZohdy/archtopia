from dataclasses import dataclass, field
from datetime import date


class CourseFull(Exception):
    pass


@dataclass
class Member:
    id: int
    name: str
    belt: str
    allergies: str
    last_training: date | None
    iban: str
    monthly_fee: int
    reminders_sent: int


@dataclass
class Course:
    id: int
    title: str
    places: int
    participants: list[int] = field(default_factory=list)

    def book(self, member: Member) -> None:
        if len(self.participants) >= self.places:
            raise CourseFull(self.title)
        self.participants.append(member.id)
