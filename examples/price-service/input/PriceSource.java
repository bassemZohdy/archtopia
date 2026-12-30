import java.util.Optional;

/** Where a price comes from. The rest of the program does not know more than this. */
public interface PriceSource {

    Optional<Price> find(String article);
}
