package poc.strategy;

/**
 * CONTEXT — runs the checkout flow but knows <b>nothing</b> about how any
 * concrete payment method works.
 *
 * <p>It simply holds a {@link PaymentStrategy} and delegates the actual
 * payment to it. Because the strategy can be swapped at runtime, the very
 * same {@code Checkout} instance can pay with a credit card for one order
 * and with WeChat Pay for the next one.</p>
 *
 * <p>This class is the counterpart of {@code DragonSlayer} in the
 * reference repo's example (see README).</p>
 */
public class Checkout {

    private PaymentStrategy strategy;
    private String strategyName; // optional display label, used for lambda strategies

    public Checkout() {
    }

    public Checkout(PaymentStrategy strategy) {
        this.strategy = strategy;
    }

    /** Swaps the payment algorithm at runtime. */
    public void setPaymentStrategy(PaymentStrategy strategy) {
        setPaymentStrategy(strategy, null);
    }

    /**
     * Swaps the payment algorithm at runtime, with an optional display label.
     *
     * <p>The label only exists so that lambda/method-reference strategies
     * (which have no meaningful class name) still show a friendly name in
     * the checkout log.</p>
     */
    public void setPaymentStrategy(PaymentStrategy strategy, String strategyName) {
        this.strategy = strategy;
        this.strategyName = strategyName;
    }

    /**
     * Pays for an order using the currently selected strategy.
     *
     * @return {@code true} if the payment was approved
     * @throws IllegalStateException if no strategy was set
     */
    public boolean pay(Order order) {
        if (strategy == null) {
            throw new IllegalStateException("No payment strategy set — call setPaymentStrategy() first.");
        }
        String method = strategyName != null ? strategyName : strategy.toString();
        System.out.println("Checkout: order " + order.getId() + " | " + order.getItem()
                + " | $" + order.getAmount() + " | method: " + method);
        boolean success = strategy.pay(order);
        System.out.println("Checkout: result = " + (success ? "PAID" : "PAYMENT FAILED"));
        System.out.println();
        return success;
    }
}
