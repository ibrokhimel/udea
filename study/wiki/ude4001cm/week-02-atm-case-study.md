---
title: "Week 2 (part 3): The ATM case study (Java)"
module: ude4001cm
week: 2
type: week
sources:
  - raw/ude4001cm/02-tw-2/atmcasestudy.zip.md
---

# Week 2 (part 3): ATM case study in Java

`atmcasestudy.zip` holds 12 Java files that together simulate a bank ATM in the console. This is the classic ATM case study from Deitel's *Java How to Program*, used to show requirements turning into an object-oriented design. (The zip itself does not name the author; the attribution comes from the course context.) No slides or task sheet came with it. All code facts below: (raw/ude4001cm/02-tw-2/atmcasestudy.zip.md).

## Big picture
- **Real ATM parts become classes:** `Screen`, `Keypad`, `CashDispenser`, `DepositSlot`.
- **The bank side:** `BankDatabase` holds `Account` objects.
- **Things the user does:** `Transaction` (abstract) with three subclasses: `BalanceInquiry`, `Withdrawal`, `Deposit`.
- **Controller:** `ATM` runs the whole session; `ATMCaseStudy` holds `main`.

```
ATMCaseStudy --creates--> ATM
ATM  has-a  Screen, Keypad, CashDispenser, DepositSlot, BankDatabase   (composition)
BankDatabase  has  Account[2]
Transaction (abstract): accountNumber, Screen, BankDatabase, abstract execute()
   ├── BalanceInquiry
   ├── Withdrawal  (+ Keypad, CashDispenser)
   └── Deposit     (+ Keypad, DepositSlot)
ATM.createTransaction() returns a Transaction -> calls execute()   (polymorphism)
```

## Class by class

### ATMCaseStudy
Only `main`: `ATM theATM = new ATM(); theATM.run();`. The entry point.

### ATM (the controller)
- **Fields:** `userAuthenticated` (boolean), `currentAccountNumber`, and one each of `Screen`, `Keypad`, `CashDispenser`, `DepositSlot`, `BankDatabase`, all created in the constructor.
- **Menu constants:** `BALANCE_INQUIRY = 1`, `WITHDRAWAL = 2`, `DEPOSIT = 3`, `EXIT = 4` (`private static final int`).
- **`run()`:** loops forever. While not authenticated: show "Welcome!" and call `authenticateUser()`. Then `performTransactions()`; on exit, reset authentication and account number and show "Thank You! Goodbye!".
- **`authenticateUser()`:** asks for the account number and then the PIN via the keypad; calls `bankDatabase.authenticateUser(accountNumber, pin)`. On success it stores the account number; otherwise shows "Invalid account number or PIN. Please try again."
- **`performTransactions()`:** loops until the user exits. Shows the main menu; for choices 1–3 it calls `createTransaction(choice)` then `currentTransaction.execute()`. For 4 it shows "Exiting the system...". Any other number gives "You did not enter a valid selection. Try again."
- **`displayMainMenu()`:** prints "1 - View my balance / 2 - Withdraw cash / 3 - Deposit funds / 4 - Exit" and returns the keypad input.
- **`createTransaction(type)`:** a simple **factory method**. It builds the right subclass and passes it only the objects it needs:
  - `BalanceInquiry(account, screen, bankDatabase)`
  - `Withdrawal(account, screen, bankDatabase, keypad, cashDispenser)`
  - `Deposit(account, screen, bankDatabase, keypad, depositSlot)`

### Screen
Console output only: `displayMessage` (print, no newline), `displayMessageLine` (println), `displayDollarAmount` (`printf("$%,.2f")`, e.g. `$1,000.00`).

### Keypad
Wraps `Scanner(System.in)`. `getInput()` returns `nextInt()`. It reads integers only; typing a non-number would crash the program with an exception, because the code has no handling for it.

### CashDispenser
- Starts with `INITIAL_COUNT = 500` bills. Amounts are divided by 20, so these are **$20 bills** ($10,000 total).
- `isSufficientCashAvailable(amount)`: true if `count >= amount/20`.
- `dispenseCash(amount)`: `count -= amount/20`.

### DepositSlot
`isEnvelopeReceived()` **always returns true**. This is a stub that simulates hardware.

### Account
- **Private fields:** `accountNumber`, `pin`, `availableBalance`, `totalBalance` (encapsulation).
- `validatePIN(userPIN)`: true if it matches.
- Getters for both balances and the account number.
- `credit(amount)`: adds to **totalBalance only**. Deposited money is not available until it is verified.
- `debit(amount)`: subtracts from **both** available and total balance.

### BankDatabase
- Holds `Account[] accounts` with two hard-coded test accounts:

| Account no. | PIN | Available | Total |
|---|---|---|---|
| 12345 | 54321 | 1000.0 | 1200.0 |
| 98765 | 56789 | 200.0 | 200.0 |

- `getAccount(number)` (private): linear search with an enhanced for-loop; returns `null` if not found.
- `authenticateUser(number, pin)`: false if the account is not found, otherwise `validatePIN`.
- `getAvailableBalance`, `getTotalBalance`, `credit`, `debit`: each finds the account and **delegates** to the `Account` method.

### Transaction (abstract superclass)
- Private `accountNumber`, `screen`, `bankDatabase`, set by the constructor; public getters.
- `abstract public void execute();` means every subclass must implement it. You cannot write `new Transaction(...)`.

### BalanceInquiry extends Transaction
`execute()` gets both balances from the database and prints "Balance Information:", " - Available balance:" and " - Total balance:", formatted with `displayDollarAmount`.

### Withdrawal extends Transaction
- Extra fields: `amount`, `keypad`, `cashDispenser`; `CANCELED = 6`.
- `displayMenuOfAmounts()`: shows 1–$20, 2–$40, 3–$60, 4–$100, 5–$200, 6–Cancel transaction. It maps input with the array `{0, 20, 40, 60, 100, 200}` and repeats on invalid input ("Invalid selection. Try again.").
- `execute()` is a do-while loop until cash is dispensed:
  1. Get the amount; if cancel, show "Canceling transaction..." and return.
  2. If `amount <= availableBalance`:
     - If the ATM has enough cash: `bankDatabase.debit`, `cashDispenser.dispenseCash`, show "Your cash has been dispensed. Please take your cash now."
     - Otherwise: "Insufficient cash available in the ATM. Please choose a smaller amount."
  3. Otherwise: "Insufficient funds in your account. Please choose a smaller amount."
- Small bug: the success message joins `"Your cash has been"` and `"dispensed..."` with no space, so it prints "beendispensed".

### Deposit extends Transaction
- Extra fields: `amount`, `keypad`, `depositSlot`; `CANCELED = 0`.
- `promptForDepositAmount()`: asks for the amount **in CENTS** (0 = cancel) and returns `input / 100` as a double (e.g. 2550 gives $25.50).
- `execute()`: if not cancelled, asks for an envelope containing $X. If the slot received it, shows "Your envelope has been received… will not be available until we verify the amount of any enclosed cash and your checks clear." and calls `bankDatabase.credit`. If not, the transaction is cancelled. Cancelling shows "Canceling transaction...".

## How a full session flows (worked example)
1. `main` → `new ATM()` → `run()`. The screen shows "Welcome!".
2. The user enters 12345 then 54321. `BankDatabase.authenticateUser` → `getAccount` → `Account.validatePIN` returns true.
3. Main menu → user picks 2. `createTransaction(2)` returns a `Withdrawal`, and `execute()` is called through a `Transaction` reference (**polymorphism / dynamic binding**).
4. User picks 4 ($100). 100 ≤ 1000 available, and 500 ≥ 5 bills, so the account is debited (available 900, total 1100) and the dispenser count becomes 495.
5. Back at the menu → 4 → "Exiting the system..." → "Thank You! Goodbye!" → "Welcome!" again.

## OOP / design concepts shown
- **Encapsulation:** private fields with public methods (Account, Transaction).
- **Inheritance:** three transaction types `extend Transaction`.
- **Abstract class and method:** `Transaction.execute()`.
- **Polymorphism:** the ATM calls `execute()` without knowing the subclass.
- **Composition ("has-a"):** the ATM owns its hardware objects and database.
- **Delegation:** BankDatabase forwards calls to Account.
- **Factory method:** `createTransaction`.
- **Constants** instead of "magic numbers" (menu options, CANCELED, INITIAL_COUNT).
- **Simulation / stubs:** the console stands in for the screen and keypad, and DepositSlot always returns true.
- It links to Week 2's requirement ideas: real ATM behaviour (authenticate, check funds, check cash, hold deposits) becomes concrete classes and methods. See [ude4001cm/week-02-requirements-analysis](week-02-requirements-analysis.md).

## Exercises in this week
No task sheet came with the code. The related class exercise in the lecture is the ACMS use case diagram and description ([ude4001cm/week-02-feasibility-scope-and-modelling](week-02-feasibility-scope-and-modelling.md)).

## Likely exam/quiz points
- Name the classes and their roles. Which are abstract? (`Transaction`.) Which extend it?
- Why `execute()` is abstract, and how the ATM uses polymorphism.
- Available balance vs total balance: deposit credits total only; withdrawal debits both.
- Withdrawal checks **two** conditions: account funds, then cash in the machine.
- Cash dispenser: 500 × $20 bills.
- Deposit amount is entered in cents; 0 cancels. In the withdrawal menu, 6 cancels.
- Authentication path: ATM → BankDatabase → Account.validatePIN.
- Test accounts 12345/54321 and 98765/56789.
