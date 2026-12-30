import java.io.IOException;
import java.math.BigDecimal;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse.BodyHandlers;
import java.nio.charset.StandardCharsets;
import java.util.Optional;

public class SupplierPrices implements PriceSource {

    private final HttpClient client = HttpClient.newHttpClient();
    private final String address;

    public SupplierPrices(String address) {
        this.address = address;
    }

    @Override
    public Optional<Price> find(String article) {
        var uri = URI.create(address + "/price/" + URLEncoder.encode(article, StandardCharsets.UTF_8));
        try {
            var answer = client.send(HttpRequest.newBuilder(uri).build(), BodyHandlers.ofString());
            return answer.statusCode() == 200
                    ? Optional.of(new Price(article, new BigDecimal(answer.body().trim()), "EUR"))
                    : Optional.empty();
        } catch (IOException error) {
            return Optional.empty();
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            return Optional.empty();
        }
    }
}
