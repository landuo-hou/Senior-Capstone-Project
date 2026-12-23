package poc.strategy;

import java.math.BigDecimal;

/**
 * Concrete strategy: pay with WeChat Pay (scan a QR code).
 *
 * <p>Demonstrates that a strategy may enforce its own business rules
 * (here: a single-payment limit) without the context knowing anything
 * about them.</p>
 */
public class WeChatPayPayment implements PaymentStrategy {

    /** WeChat Pay refuses single payments above this amount. */
    private static final BigDecimal SINGLE_PAYMENT_LIMIT = new BigDecimal("5000");

    private final String userNickname;

    public WeChatPayPayment(String userNickname) {
        this.userNickname = userNickname;
    }

    @Override
    public boolean pay(Order order) {
        System.out.println("   [WeChatPayPayment] Showing QR code for $" + order.getAmount() + " ...");
        if (order.getAmount().compareTo(SINGLE_PAYMENT_LIMIT) > 0) {
            System.out.println("   [WeChatPayPayment] FAILED: exceeds the WeChat Pay single-payment limit of $"
                    + SINGLE_PAYMENT_LIMIT);
            return false;
        }
        System.out.println("   [WeChatPayPayment] QR code scanned and payment confirmed by " + userNickname);
        return true;
    }

    @Override
    public String toString() {
        return "WeChat Pay (" + userNickname + ")";
    }
}
