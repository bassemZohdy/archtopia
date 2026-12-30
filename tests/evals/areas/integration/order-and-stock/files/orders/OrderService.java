package shop.orders;

import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class OrderService {

    private final OrderRepository orders;
    private final KafkaTemplate<String, OrderPlaced> kafka;

    OrderService(OrderRepository orders, KafkaTemplate<String, OrderPlaced> kafka) {
        this.orders = orders;
        this.kafka = kafka;
    }

    @Transactional
    public Order place(NewOrder request) {
        Order order = orders.save(Order.from(request));
        kafka.send("orders.placed", order.id().toString(), OrderPlaced.of(order));
        return order;
    }
}
