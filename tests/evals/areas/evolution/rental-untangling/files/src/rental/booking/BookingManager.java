package rental.booking;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.time.LocalDate;
import java.time.temporal.ChronoUnit;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.mail.SimpleMailMessage;
import org.springframework.mail.javamail.JavaMailSender;
import rental.invoicing.InvoiceService;

public class BookingManager {

    private final JdbcTemplate db;
    private final JavaMailSender mail;
    private final InvoiceService invoices;

    public BookingManager(JdbcTemplate db, JavaMailSender mail) {
        this.db = db;
        this.mail = mail;
        this.invoices = new InvoiceService(this, db);
    }

    public void book(long carId, String customer, LocalDate from, LocalDate to) {
        Integer taken = db.queryForObject(
                "SELECT count(*) FROM bookings WHERE car = ? AND day_from <= ? AND day_to >= ?",
                Integer.class, carId, to, from);
        if (taken != null && taken > 0) {
            throw new IllegalStateException("The car is taken");
        }
        db.update("INSERT INTO bookings (car, customer, day_from, day_to) VALUES (?, ?, ?, ?)",
                carId, customer, from, to);
        invoices.write(carId, customer, from, to);
        SimpleMailMessage message = new SimpleMailMessage();
        message.setTo(customer);
        message.setText("Your car waits for you on " + from + ".");
        mail.send(message);
    }

    public BigDecimal price(long carId, LocalDate from, LocalDate to) {
        BigDecimal perDay = db.queryForObject("SELECT per_day FROM cars WHERE id = ?", BigDecimal.class, carId);
        long days = ChronoUnit.DAYS.between(from, to) + 1;
        BigDecimal net = perDay.multiply(BigDecimal.valueOf(days));
        return days >= 7 ? net.multiply(new BigDecimal("0.9")) : net;
    }

    public BigDecimal vat(BigDecimal net) {
        return net.multiply(new BigDecimal("0.19")).setScale(2, RoundingMode.HALF_UP);
    }

    public String monthlyReport(int year, int month) {
        StringBuilder csv = new StringBuilder("car;bookings\n");
        db.query("SELECT car, count(*) AS n FROM bookings WHERE extract(year FROM day_from) = ? "
                        + "AND extract(month FROM day_from) = ? GROUP BY car",
                row -> { csv.append(row.getLong("car")).append(';').append(row.getInt("n")).append('\n'); },
                year, month);
        return csv.toString();
    }
}
