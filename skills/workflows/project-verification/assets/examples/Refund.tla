---- MODULE Refund ----
EXTENDS Naturals

CONSTANTS Workers, Atomic

VARIABLES status, pc, refunds

vars == <<status, pc, refunds>>

Init ==
    /\ status = "paid"
    /\ pc = [w \in Workers |-> "read"]
    /\ refunds = 0

Read(w) ==
    /\ ~Atomic
    /\ pc[w] = "read"
    /\ status = "paid"
    /\ pc' = [pc EXCEPT ![w] = "write"]
    /\ UNCHANGED <<status, refunds>>

Write(w) ==
    /\ IF Atomic THEN pc[w] = "read" /\ status = "paid" ELSE pc[w] = "write"
    /\ status' = "refunded"
    /\ refunds' = refunds + 1
    /\ pc' = [pc EXCEPT ![w] = "done"]

Next == \E w \in Workers : Read(w) \/ Write(w)

Spec == Init /\ [][Next]_vars

RefundedAtMostOnce == refunds <= 1
====
