package shop.checkout;

import org.springframework.stereotype.Component;
import org.springframework.web.client.ResourceAccessException;
import org.springframework.web.client.RestClient;

@Component
public class PaymentClient {

    private final RestClient provider;

    PaymentClient(RestClient paymentRestClient) {
        this.provider = paymentRestClient;
    }

    public Receipt charge(String basketId, long cents) throws InterruptedException {
        for (int attempt = 1; ; attempt++) {
            try {
                return provider.post().uri("/charges")
                        .body(new Charge(basketId, cents))
                        .retrieve().body(Receipt.class);
            } catch (ResourceAccessException slowOrDown) {
                if (attempt == 3) {
                    throw new PaymentFailed(basketId, slowOrDown);
                }
                Thread.sleep(1000);
            }
        }
    }
}
