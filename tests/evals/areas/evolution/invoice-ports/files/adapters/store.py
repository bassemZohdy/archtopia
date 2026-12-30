from sqlalchemy import insert, select
from sqlalchemy.engine import Engine, Row

from adapters.tables import invoices
from domain.invoice import Invoice


class SqlInvoiceStore:
    def __init__(self, engine: Engine):
        self.engine = engine

    def add(self, invoice: Invoice) -> None:
        with self.engine.begin() as connection:
            connection.execute(insert(invoices).values(**vars(invoice)))

    def find(self, number: str) -> Row | None:
        with self.engine.connect() as connection:
            return connection.execute(select(invoices).where(invoices.c.number == number)).first()
