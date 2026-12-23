package poc.strategy;

/**
 * Concrete strategy: pay with a PayPal account.
 *
 * <p>Same single-method contract as every other strategy, but a completely
 * different workflow underneath (redirect to PayPal and get an
 * authorization for the account e-mail).</p>
 */
public class PaypalPayment implements PaymentStrategy {

    private final String accountEmail;

    public PaypalPayment(String accountEmail) {
        this.accountEmail = accountEmail;
    }

    @Override
    public boolean pay(Order order) {
        System.out.println("   [PaypalPayment] Redirecting to PayPal for $" + order.getAmount() + " ...");
        System.out.println("   [PaypalPayment] Authorized by " + accountEmail);
        return true;
    }

    @Override
    public String toString() {
        return "PayPal (" + accountEmail + ")";
    }
}
