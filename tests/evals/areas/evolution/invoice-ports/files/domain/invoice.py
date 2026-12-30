from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass(frozen=True)
class Invoice:
    number: str
    customer: str
    total: Decimal
    due: date

    def is_overdue(self, today: date) -> bool:
        return today > self.due
