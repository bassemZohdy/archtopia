package rental.invoicing;

import java.math.BigDecimal;
import java.time.LocalDate;
import org.springframework.jdbc.core.JdbcTemplate;
import rental.booking.BookingManager;

public class InvoiceService {

    private final BookingManager manager;
    private final JdbcTemplate db;

    public InvoiceService(BookingManager manager, JdbcTemplate db) {
        this.manager = manager;
        this.db = db;
    }

    public void write(long carId, String customer, LocalDate from, LocalDate to) {
        BigDecimal net = manager.price(carId, from, to);
        db.update("INSERT INTO invoices (car, customer, net, vat) VALUES (?, ?, ?, ?)",
                carId, customer, net, manager.vat(net));
    }
}
