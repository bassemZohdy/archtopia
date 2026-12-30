import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.concurrent.ConcurrentHashMap;

/** Looks for a price: first in memory, then in our database, then at the supplier. */
public class Prices {

    private final Map<String, Price> known = new ConcurrentHashMap<>();
    private final List<PriceSource> sources;

    public Prices(List<PriceSource> sources) {
        this.sources = sources;
    }

    public Optional<Price> find(String article) {
        var price = known.get(article);
        if (price != null) {
            return Optional.of(price);
        }
        for (var source : sources) {
            var found = source.find(article);
            if (found.isPresent()) {
                known.put(article, found.get());
                return found;
            }
        }
        return Optional.empty();
    }

    public List<Price> findAll(List<String> articles) {
        return articles.stream().map(this::find).flatMap(Optional::stream).toList();
    }
}
