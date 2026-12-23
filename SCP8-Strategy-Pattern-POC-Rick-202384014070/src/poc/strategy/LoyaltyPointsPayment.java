package poc.strategy;

import java.math.BigDecimal;

/**
 * Concrete strategy added <b>after</b> the rest of the system was finished.
 *
 * <p>This is the "Open/Closed principle" payoff of the Strategy pattern:
 * supporting a brand-new payment method (redeeming loyalty points) requires
 * zero changes to {@link Checkout} or to any existing strategy — we only
 * add this one new class.</p>
 */
public class LoyaltyPointsPayment implements PaymentStrategy {

    private final BigDecimal availablePoints;

    /** @param availablePoints points balance, 1 point == $1 in this P.O.C. */
    public LoyaltyPointsPayment(int availablePoints) {
        this.availablePoints = BigDecimal.valueOf(availablePoints);
    }

    @Override
    public boolean pay(Order order) {
        System.out.println("   [LoyaltyPointsPayment] Redeeming points for $" + order.getAmount() + " ...");
        if (availablePoints.compareTo(order.getAmount()) < 0) {
            System.out.println("   [LoyaltyPointsPayment] FAILED: only " + availablePoints
                    + " points available.");
            return false;
        }
        System.out.println("   [LoyaltyPointsPayment] Redeemed. Remaining balance: "
                + availablePoints.subtract(order.getAmount()) + " points.");
        return true;
    }

    @Override
    public String toString() {
        return "Loyalty Points (" + availablePoints + " points)";
    }
}
