import java.sql.SQLException;
import java.util.Optional;
import javax.sql.DataSource;

public class DatabasePrices implements PriceSource {

    private final DataSource database;

    public DatabasePrices(DataSource database) {
        this.database = database;
    }

    @Override
    public Optional<Price> find(String article) {
        var sql = "SELECT article, amount, currency FROM prices WHERE article = '" + article + "'";
        try (var connection = database.getConnection();
                var statement = connection.createStatement();
                var rows = statement.executeQuery(sql)) {
            return rows.next() ? Optional.of(Price.from(rows)) : Optional.empty();
        } catch (SQLException error) {
            throw new IllegalStateException("The database does not answer", error);
        }
    }
}
