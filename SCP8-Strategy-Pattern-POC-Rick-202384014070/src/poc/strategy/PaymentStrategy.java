package poc.strategy;

/**
 * <p>STRATEGY (a.k.a. Policy) — the "family of algorithms" abstraction.</p>
 *
 * <p>Intent (GoF): <i>"Define a family of algorithms, encapsulate each one,
 * and make them interchangeable. Strategy lets the algorithm vary
 * independently from clients that use it."</i></p>
 *
 * <p>In this P.O.C. the interchangeable algorithm is "how to pay for an
 * order". Every concrete payment method (credit card, PayPal, WeChat Pay,
 * loyalty points, ...) implements this one method. The client
 * ({@link Checkout}) only knows this interface, never the concrete
 * classes, so new payment methods can be added without touching the
 * checkout flow.</p>
 *
 * <p>The interface is a {@link FunctionalInterface} on purpose: modern
 * Java allows supplying the strategy inline as a lambda or a method
 * reference (see {@code StrategyPocApp#payCashOnDelivery} and the
 * {@code LambdaStrategy} example in the reference repo).</p>
 *
 * @see <a href="https://github.com/iluwatar/java-design-patterns/tree/master/strategy">iluwatar/java-design-patterns — strategy</a>
 */
@FunctionalInterface
public interface PaymentStrategy {

    /**
     * Attempts to pay for the given order.
     *
     * @param order the order to pay for
     * @return {@code true} when the payment was approved, {@code false} otherwise
     */
    boolean pay(Order order);
}
