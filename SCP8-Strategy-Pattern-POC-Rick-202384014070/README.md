# SCP8 — Design Patterns Assignment: **Strategy** Pattern P.O.C.

**Author:** Rick (Student ID 202384014070)

**Repository studied:** [iluwatar/java-design-patterns](https://github.com/iluwatar/java-design-patterns)
(module [`strategy`](https://github.com/iluwatar/java-design-patterns/tree/master/strategy) — the *"dragon slaying"* example)

---

## 1. The assignment

1. Find the GitHub repo: <https://github.com/iluwatar/java-design-patterns>
2. Choose a pattern, study it, and implement it with **my own example** as a P.O.C.
3. Push the implementation to my GitHub project (or bring it to class on a USB dongle).

---

## 2. Pattern chosen: **Strategy** (a.k.a. *Policy*)

I chose the **Strategy** pattern because it is one of the most common behavioral
patterns in real code (e.g. `java.util.Comparator`, payment gateways, Spring's
`Resource` resolution, game AI difficulty levels) and because its structure is
small enough to study thoroughly while still being impressive to demo.

### Intent (GoF)

> *"Define a family of algorithms, encapsulate each one, and make them
> interchangeable. Strategy lets the algorithm vary independently from
> clients that use it."*

### What the reference repo teaches

The repo's example models a **Dragon Slayer**: the `DragonSlayer` (context)
holds a `DragonSlayingStrategy` and can switch between `MeleeStrategy`,
`ProjectileStrategy` and `SpellStrategy` at runtime. A second class,
`LambdaStrategy`, shows that since Java 8 the strategy interface can be a
`@FunctionalInterface` and strategies can be passed as lambdas or method
references instead of separate classes.

| Repo example (dragon slaying) | My P.O.C. (online-store checkout) |
|---|---|
| `DragonSlayingStrategy` (interface) | `PaymentStrategy` (interface) |
| `DragonSlayer` (context) | `Checkout` (context) |
| `MeleeStrategy` / `ProjectileStrategy` / `SpellStrategy` | `CreditCardPayment` / `PaypalPayment` / `WeChatPayPayment` |
| `LambdaStrategy` | method reference `StrategyPocApp::payCashOnDelivery` |

### Participants

| Role | Who it is | Responsibility |
|---|---|---|
| **Strategy** | `PaymentStrategy` | Declares the common interface of the algorithm family (`pay(Order)`). |
| **ConcreteStrategy** | `CreditCardPayment`, `PaypalPayment`, `WeChatPayPayment`, `LoyaltyPointsPayment` | Each implements one variant of the algorithm, with its own state and rules. |
| **Context** | `Checkout` | Holds a reference to a `Strategy`, delegates to it, and allows swapping it at runtime. |

### When to use it

* Many related classes differ only in their behaviour, not in their data.
* You need different variants of the same algorithm (payment, shipping,
  compression, sorting, validation…).
* You want to select the algorithm **at runtime** (user choice, config, A/B test).
* You want to avoid big `if/else` or `switch` statements over an algorithm type.
* A class defines many behaviours that appear as conditional branches in its methods.

### Trade-offs

**Pros**
* Swapping algorithms at runtime — behaviour changes without changing the context.
* **Open/Closed principle**: new algorithms are added as new classes; the
  context and existing strategies are never touched.
* Strategies are isolated, independently testable units (single responsibility).
* With a `@FunctionalInterface`, lambdas remove almost all boilerplate.

**Cons**
* Clients must know that the concrete strategies differ (they pick one).
* One extra class per algorithm variant → more objects in the system.
* For only two or three fixed variants, a simple conditional may be simpler —
  the pattern pays off when variants grow or change often.

### Class diagram of this P.O.C.

```text
+---------------------+          strategy   +-----------------------+
|      Checkout       |-------------------> |  <<interface>>        |
|     (Context)       |                     |   PaymentStrategy     |
+---------------------+                     +-----------------------+
| setPaymentStrategy()|                     | + pay(order): boolean |
| pay(order): boolean |                     +-----------------------+
+---------------------+                                ^
                                                       |
          +---------------------+----------------------+---------------------+
          |                     |                      |                     |
 +------------------+  +----------------+  +-------------------+  +--------------------+
 | CreditCardPayment|  | PaypalPayment  |  | WeChatPayPayment  |  | LoyaltyPointsPayment|
 +------------------+  +----------------+  +-------------------+  +--------------------+
```

---

## 3. The P.O.C.: interchangeable payment methods for a checkout

**My own example:** an online-store checkout that can pay the *same order*
with different payment methods. Each payment method is one concrete
`PaymentStrategy`; the `Checkout` context never changes when a new method
appears.

### Files

```
strategy-pattern-poc/
├── README.md                     this file (study notes + run guide)
├── run.bat                       Windows: compile & run
├── run.sh                        macOS/Linux: compile & run
└── src/poc/strategy/
    ├── PaymentStrategy.java      STRATEGY interface (@FunctionalInterface)
    ├── Checkout.java             CONTEXT — holds a strategy, delegates to it
    ├── Order.java                simple order model (id, item, amount)
    ├── CreditCardPayment.java    concrete strategy (has its own state: credit limit)
    ├── PaypalPayment.java        concrete strategy (account e-mail workflow)
    ├── WeChatPayPayment.java     concrete strategy (QR code + payment limit)
    ├── LoyaltyPointsPayment.java NEW strategy added later — zero context changes
    └── StrategyPocApp.java       P.O.C. demo (main)
```

### What the demo proves (6 scenes)

1. **Concrete strategy** — pay with a credit card via `Checkout`.
2. **Runtime switching** — the *same* `Checkout` instance pays the *same* order
   with PayPal instead, by calling `setPaymentStrategy(...)`.
3. **Strategies own their state and rules** — a card with a $500 limit
   **declines** a $1499 laptop without the context knowing why.
4. **Different rule sets per strategy** — WeChat Pay enforces its own
   single-payment limit and approves the same laptop.
5. **Modern Java style** — `PaymentStrategy` is a `@FunctionalInterface`, so a
   plain method reference acts as a strategy (like the repo's `LambdaStrategy`).
6. **Open/Closed payoff** — `LoyaltyPointsPayment` was added *after* the system
   was finished; `Checkout` and all existing strategies were never modified.

---

## 4. How to run

Any JDK **8 or newer** works (the code deliberately avoids records/`var` so it
compiles on JDK 8 too).

**Windows**

```bat
run.bat
```

or manually:

```bat
mkdir out
javac -encoding UTF-8 -d out src\poc\strategy\*.java
java -cp out poc.strategy.StrategyPocApp
```

**macOS / Linux**

```sh
./run.sh
```

or manually:

```sh
mkdir -p out
javac -encoding UTF-8 -d out src/poc/strategy/*.java
java -cp out poc.strategy.StrategyPocApp
```

### Expected output (order ids are random UUIDs and change on every run)

```text
=== Scene 1: pay with a CREDIT CARD (concrete strategy) ===
Checkout: order CA0D9EDA | Wireless Headphones | $129.99 | method: Credit Card (VISA **** 4242)
   [CreditCardPayment] Charging $129.99 to Rick's card VISA **** 4242 ...
   [CreditCardPayment] Approved by the issuing bank.
Checkout: result = PAID

=== Scene 2: SAME context, strategy swapped at runtime to PAYPAL ===
Checkout: order CA0D9EDA | Wireless Headphones | $129.99 | method: PayPal (rick@example.com)
   [PaypalPayment] Redirecting to PayPal for $129.99 ...
   [PaypalPayment] Authorized by rick@example.com
Checkout: result = PAID

=== Scene 3: credit card WITHOUT enough credit (strategy owns its state) ===
Checkout: order EE479EE5 | Gaming Laptop | $1499.00 | method: Credit Card (VISA **** 4242)
   [CreditCardPayment] Charging $1499.00 to Rick's card VISA **** 4242 ...
   [CreditCardPayment] DECLINED: amount exceeds the credit limit of $500
Checkout: result = PAYMENT FAILED

=== Scene 4: WECHAT PAY enforces its own single-payment limit ===
Checkout: order EE479EE5 | Gaming Laptop | $1499.00 | method: WeChat Pay (Rick)
   [WeChatPayPayment] Showing QR code for $1499.00 ...
   [WeChatPayPayment] QR code scanned and payment confirmed by Rick
Checkout: result = PAID

=== Scene 5: modern Java - strategy as a METHOD REFERENCE ===
Checkout: order CA0D9EDA | Wireless Headphones | $129.99 | method: Cash on Delivery (method reference)
   [CashOnDelivery] $129.99 will be collected by the courier on delivery.
Checkout: result = PAID

=== Scene 6: NEW method added later, zero changes to Checkout (Open/Closed) ===
Checkout: order CA0D9EDA | Wireless Headphones | $129.99 | method: Loyalty Points (250 points)
   [LoyaltyPointsPayment] Redeeming points for $129.99 ...
   [LoyaltyPointsPayment] Redeemed. Remaining balance: 120.01 points.
Checkout: result = PAID
```

---

## 5. References

* [iluwatar/java-design-patterns — strategy module](https://github.com/iluwatar/java-design-patterns/tree/master/strategy)
  * [App.java (repo example)](https://github.com/iluwatar/java-design-patterns/blob/master/strategy/src/main/java/com/iluwatar/strategy/App.java)
  * [LambdaStrategy.java (repo example)](https://github.com/iluwatar/java-design-patterns/blob/master/strategy/src/main/java/com/iluwatar/strategy/LambdaStrategy.java)
  * [strategy/README.md (repo docs)](https://github.com/iluwatar/java-design-patterns/blob/master/strategy/README.md)
* Gamma, Helm, Johnson, Vlissides — *Design Patterns* (GoF), Strategy chapter.
* [Refactoring.Guru — Strategy](https://refactoring.guru/design-patterns/strategy)
