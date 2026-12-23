package poc.strategy;

import java.math.BigDecimal;
import java.util.UUID;

/**
 * A simple customer order used by the P.O.C.
 *
 * <p>Deliberately written as a plain POJO (no records, no {@code var})
 * so the project compiles on any JDK from Java 8 upwards.</p>
 */
public class Order {

    private final String id;
    private final String item;
    private final BigDecimal amount;

    /** Creates an order with an auto-generated id. */
    public Order(String item, String amount) {
        this(UUID.randomUUID().toString().substring(0, 8).toUpperCase(),
                item,
                new BigDecimal(amount));
    }

    public Order(String id, String item, BigDecimal amount) {
        this.id = id;
        this.item = item;
        this.amount = amount;
    }

    public String getId() {
        return id;
    }

    public String getItem() {
        return item;
    }

    public BigDecimal getAmount() {
        return amount;
    }
}
