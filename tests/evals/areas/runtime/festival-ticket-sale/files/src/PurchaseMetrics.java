package tickets;

import io.micrometer.core.instrument.MeterRegistry;
import java.time.Duration;
import org.springframework.stereotype.Component;

@Component
public class PurchaseMetrics {

    private final MeterRegistry registry;

    PurchaseMetrics(MeterRegistry registry) {
        this.registry = registry;
    }

    public void purchased(String customerId, String event, Duration took) {
        registry.timer("purchase", "customer", customerId, "event", event).record(took);
    }
}
