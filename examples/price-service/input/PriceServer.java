import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.net.InetSocketAddress;
import java.net.URLDecoder;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.concurrent.Executors;
import java.util.stream.Collectors;

public class PriceServer {

    public static HttpServer start(int port, Prices prices) throws IOException {
        var server = HttpServer.create(new InetSocketAddress(port), 0);
        server.setExecutor(Executors.newFixedThreadPool(8));
        server.createContext("/price", exchange -> answer(exchange, prices.findAll(List.of(value(exchange)))));
        server.createContext("/prices", exchange -> answer(exchange, prices.findAll(List.of(value(exchange).split(",")))));
        server.start();
        return server;
    }

    private static String value(HttpExchange exchange) {
        var query = exchange.getRequestURI().getRawQuery();
        return URLDecoder.decode(query.substring(query.indexOf('=') + 1), StandardCharsets.UTF_8);
    }

    private static void answer(HttpExchange exchange, List<Price> found) throws IOException {
        var body = found.stream()
                .map(price -> price.article() + " " + price.amount() + " " + price.currency())
                .collect(Collectors.joining("\n"))
                .getBytes(StandardCharsets.UTF_8);
        exchange.sendResponseHeaders(found.isEmpty() ? 404 : 200, found.isEmpty() ? -1 : body.length);
        try (exchange; var out = exchange.getResponseBody()) {
            if (!found.isEmpty()) {
                out.write(body);
            }
        }
    }
}
