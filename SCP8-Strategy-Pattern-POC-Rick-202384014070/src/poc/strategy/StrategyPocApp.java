package poc.strategy;

/**
 * P.O.C. (proof of concept) for the <b>Strategy</b> design pattern.
 *
 * <p>Course: SCP8 — Design Patterns assignment</p>
 * <p>Author: Rick (Student ID 202384014070)</p>
 * <p>Reference repository studied:
 * <a href="https://github.com/iluwatar/java-design-patterns">iluwatar/java-design-patterns</a>
 * (module {@code strategy} — the "dragon slaying" example).</p>
 *
 * <p><b>My own example:</b> an online store checkout that can pay with
 * different, interchangeable payment methods. Each method is one concrete
 * {@link PaymentStrategy}; the {@link Checkout} context never changes.</p>
 *
 * <p>Run: {@code java -cp out poc.strategy.StrategyPocApp}
 * (compile first, see README.md).</p>
 */
public class StrategyPocApp {

    public static void main(String[] args) {
        Checkout checkout = new Checkout();

        Order headphones = new Order("Wireless Headphones", "129.99");
        Order laptop = new Order("Gaming Laptop", "1499.00");

        System.out.println("=== Scene 1: pay with a CREDIT CARD (concrete strategy) ===");
        checkout.setPaymentStrategy(new CreditCardPayment("Rick", "VISA **** 4242", "500"));
        checkout.pay(headphones);

        System.out.println("=== Scene 2: SAME context, strategy swapped at runtime to PAYPAL ===");
        checkout.setPaymentStrategy(new PaypalPayment("rick@example.com"));
        checkout.pay(headphones);

        System.out.println("=== Scene 3: credit card WITHOUT enough credit (strategy owns its state) ===");
        checkout.setPaymentStrategy(new CreditCardPayment("Rick", "VISA **** 4242", "500"));
        checkout.pay(laptop); // 1499.00 > 500 limit -> declined

        System.out.println("=== Scene 4: WECHAT PAY enforces its own single-payment limit ===");
        checkout.setPaymentStrategy(new WeChatPayPayment("Rick"));
        checkout.pay(laptop); // 1499.00 <= 5000 limit -> approved

        System.out.println("=== Scene 5: modern Java - strategy as a METHOD REFERENCE ===");
        checkout.setPaymentStrategy(StrategyPocApp::payCashOnDelivery,
                "Cash on Delivery (method reference)");
        checkout.pay(headphones);

        System.out.println("=== Scene 6: NEW method added later, zero changes to Checkout (Open/Closed) ===");
        checkout.setPaymentStrategy(new LoyaltyPointsPayment(250));
        checkout.pay(headphones);
    }

    /**
     * The strategy interface is a functional interface, so a plain method
     * can act as a strategy — the same trick the reference repo shows in
     * its {@code LambdaStrategy} class.
     */
    private static boolean payCashOnDelivery(Order order) {
        System.out.println("   [CashOnDelivery] $" + order.getAmount()
                + " will be collected by the courier on delivery.");
        return true;
    }
}
