from datetime import timedelta
from decimal import Decimal

from sqlalchemy.exc import IntegrityError

from adapters.mailer import SmtpMailer
from domain.invoice import Invoice
from domain.ports import Clock, InvoiceStore


class NumberTaken(Exception):
    pass


class Billing:
    def __init__(self, store: InvoiceStore, clock: Clock):
        self.store = store
        self.clock = clock

    def bill(self, number: str, customer: str, total: Decimal) -> Invoice:
        invoice = Invoice(number, customer, total, self.clock.today() + timedelta(days=14))
        try:
            self.store.add(invoice)
        except IntegrityError as error:
            raise NumberTaken(number) from error
        SmtpMailer().send(customer, f"Invoice {number}: {total} EUR")
        return invoice
