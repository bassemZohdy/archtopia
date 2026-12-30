from typing import Protocol

from sqlalchemy.engine import Row

from domain.invoice import Invoice


class InvoiceStore(Protocol):
    def add(self, invoice: Invoice) -> None: ...

    def find(self, number: str) -> Row | None: ...


class Clock(Protocol):
    def today(self): ...
