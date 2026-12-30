package shop.stock;

import org.springframework.kafka.annotation.KafkaListener;
import org.springframework.stereotype.Component;

@Component
public class StockListener {

    private final StockRepository stock;
    private final HandledEventRepository handled;

    StockListener(StockRepository stock, HandledEventRepository handled) {
        this.stock = stock;
        this.handled = handled;
    }

    @KafkaListener(topics = "orders.placed", groupId = "stock")
    public void on(OrderPlaced event) {
        if (handled.existsById(event.eventId())) {
            return;
        }
        for (OrderLine line : event.lines()) {
            stock.reserve(line.article(), line.quantity());
        }
        handled.save(new HandledEvent(event.eventId()));
    }
}
