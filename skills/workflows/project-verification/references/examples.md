# Worked examples

Synthetic cases for choosing a control. [guardrails.py](../assets/examples/guardrails.py) runs the first three with Python 3.11+ and no dependencies; each has a rejected and an accepted case. Adapt the idea to the project's own test runner and linter rather than copying the file.

```sh
python3 assets/examples/guardrails.py
```

## Forbidden dependency

Before: "Domain code must not import infrastructure. Check your imports."

After: "The domain stays independent of storage so it can be tested without it. Enforced by `<command>`."

The check illustrates a few syntactic forms: `import`, absolute and relative `from` imports, and literal direct calls to `__import__` or `importlib.import_module`. It misses aliased or imported `import_module`, re-exports, names built at runtime, and injected objects. It is not a dependency resolver or a security control. For a critical boundary, use the project's symbol or dependency-graph analysis and test the ways around it.

## Money invariant

Before: "Be careful with rounding when splitting a bill."

After: "Amounts are integer cents." The property is that shares are non-negative integers that add up to the total and differ by at most one cent. It is enumerated for totals up to 500 cents and 1 to 12 parts, and says nothing outside those bounds, or about currencies and who receives the remainder.

The single example `split(100, 4) == [25, 25, 25, 25]` is now redundant: both injected defects that it can catch are also caught by the property, which catches one it misses. Remove it only after showing that. Keep a named example when it records a decision, such as which payer gets the extra cent.

## State transition

Before: "Never refund an order that was not paid, or refund it twice."

After: the check explores every state reachable through the real transition function and returns the shortest sequence of events that breaks the rule. Exploring the production function is exhaustive testing of this pure function, not a proof about the application: it ignores storage, concurrent requests, and the payment provider, and it cannot see a second payout that leaves the status unchanged.

## Concurrent transition

Two workers that each read "paid" and then refund pass the sequential check above. [Refund.tla](../assets/examples/Refund.tla) models the two steps. With [TLC](https://lamport.azurewebsites.net/tla/tools.html), `RefundRace.cfg` produces a double-refund counterexample and `Refund.cfg`, where check and write are one step, passes. Both set `CHECK_DEADLOCK FALSE` because the model is meant to stop once the order is refunded, and only the safety property is checked. Verify the JAR first:

```sh
if echo "936a262061c914694dfd669a543be24573c45d5aa0ff20a8b96b23d01e050e88  tla2tools.jar" | sha256sum -c; then
  java -cp tla2tools.jar tlc2.TLC -config RefundRace.cfg Refund.tla
  java -cp tla2tools.jar tlc2.TLC -config Refund.cfg Refund.tla
fi
```

The checksum is for TLC [1.7.4](https://github.com/tlaplus/tlaplus/releases/tag/v1.7.4). TLC is not a prerequisite of this skill.

Limits: two workers, one order, no crash, retry, or provider timeout. The model does not show that the code performs the step atomically; an integration test against the real database must check that, and a uniqueness constraint may be the cheaper control.

## A rule that stays in text

"Refund messages tell the customer what happens next, without promising a bank delay we do not control." A reviewer can judge it; a text match would reject good wording and accept bad wording.
