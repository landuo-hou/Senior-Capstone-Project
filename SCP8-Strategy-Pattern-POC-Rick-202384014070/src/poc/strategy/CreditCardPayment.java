package poc.strategy;

import java.math.BigDecimal;

/**
 * Concrete strategy: pay with a credit card.
 *
 * <p>Note that each concrete strategy can carry its <b>own state</b> — here
 * the card holder, the masked card number and the credit limit. The strategy
 * decides by itself whether a payment can be approved (amount vs. limit).</p>
 */
public class CreditCardPayment implements PaymentStrategy {

    private final String holder;
    private final String maskedNumber;
    private final BigDecimal creditLimit;

    public CreditCardPayment(String holder, String maskedNumber, String creditLimit) {
        this.holder = holder;
        this.maskedNumber = maskedNumber;
        this.creditLimit = new BigDecimal(creditLimit);
    }

    @Override
    public boolean pay(Order order) {
        System.out.println("   [CreditCardPayment] Charging $" + order.getAmount()
                + " to " + holder + "'s card " + maskedNumber + " ...");
        if (order.getAmount().compareTo(creditLimit) > 0) {
            System.out.println("   [CreditCardPayment] DECLINED: amount exceeds the credit limit of $"
                    + creditLimit);
            return false;
        }
        System.out.println("   [CreditCardPayment] Approved by the issuing bank.");
        return true;
    }

    @Override
    public String toString() {
        return "Credit Card (" + maskedNumber + ")";
    }
}
