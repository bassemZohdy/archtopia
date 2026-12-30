import java.math.BigDecimal;
import java.sql.ResultSet;
import java.sql.SQLException;

/** The price of one article. */
public record Price(String article, BigDecimal amount, String currency) {

    public Price {
        if (amount.signum() < 0) {
            throw new IllegalArgumentException("A price is never below zero");
        }
    }

    public static Price from(ResultSet row) throws SQLException {
        return new Price(row.getString("article"), row.getBigDecimal("amount"), row.getString("currency"));
    }
}
