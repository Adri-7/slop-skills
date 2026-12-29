import ast
import unittest
from collections import deque


def forbidden_imports(source, module, forbidden="shop.infra"):
    package = module.split(".")[:-1]
    found = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            names = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            base = package[: len(package) - node.level + 1] if node.level else []
            prefix = ".".join(base + ([node.module] if node.module else []))
            names = [f"{prefix}.{alias.name}" for alias in node.names]
        elif isinstance(node, ast.Call) and node.args:
            callee = ast.unparse(node.func)
            target = node.args[0]
            dynamic = callee in ("__import__", "importlib.import_module")
            names = [target.value] if dynamic and isinstance(target, ast.Constant) else []
        else:
            continue
        found += [n for n in names if n == forbidden or n.startswith(forbidden + ".")]
    return found


def split_violation(split):
    for total in range(501):
        for parts in range(1, 13):
            shares = split(total, parts)
            if (
                len(shares) != parts
                or any(type(share) is not int or share < 0 for share in shares)
                or sum(shares) != total
                or max(shares) - min(shares) > 1
            ):
                return total, parts, shares
    return None


def split_cents(total, parts):
    share, extra = divmod(total, parts)
    return [share + (i < extra) for i in range(parts)]


EVENTS = ("pay", "cancel", "refund")
TRANSITIONS = {
    ("new", "pay"): "paid",
    ("new", "cancel"): "cancelled",
    ("paid", "refund"): "refunded",
}


def next_status(status, event):
    return TRANSITIONS.get((status, event), status)


def refund_violation(step):
    queue = deque([("new", 0, 0, ())])
    seen = set()
    while queue:
        status, payments, refunds, trace = queue.popleft()
        if refunds > payments or refunds > 1:
            return trace
        for event in EVENTS:
            after = step(status, event)
            changed = after != status
            state = (
                after,
                min(payments + (changed and after == "paid"), 2),
                min(refunds + (changed and after == "refunded"), 2),
            )
            if state not in seen:
                seen.add(state)
                queue.append((*state, trace + (event,)))
    return None


class ForbiddenDependency(unittest.TestCase):
    def test_rejects_each_import_form(self):
        for source in (
            "import shop.infra.db",
            "import shop.infra.db as storage",
            "from shop.infra import db",
            "from shop import infra",
            "from .. import infra",
            "from ..infra.db import save",
            "importlib.import_module('shop.infra.db')",
        ):
            with self.subTest(source=source):
                self.assertTrue(forbidden_imports(source, "shop.domain.order"))

    def test_accepts_allowed_imports(self):
        source = "from .money import Money\nimport shop.infrared\nfrom shop.domain import tax"
        self.assertEqual(forbidden_imports(source, "shop.domain.order"), [])


class MoneyInvariant(unittest.TestCase):
    def test_accepts_exact_split(self):
        self.assertIsNone(split_violation(split_cents))

    def test_rejects_lost_and_uneven_cents(self):
        broken = {
            "drops the remainder": lambda t, p: [t // p] * p,
            "gives it all to one payer": lambda t, p: [t // p + t % p] + [t // p] * (p - 1),
            "rounds each share up": lambda t, p: [-(-t // p)] * p,
            "splits a cent in half": lambda t, p: [t / 2] * 2 if p == 2 and t % 2 else split_cents(t, p),
        }
        for name, split in broken.items():
            with self.subTest(name):
                self.assertIsNotNone(split_violation(split))

    def test_property_replaces_the_even_example(self):
        def passes_example(split):
            return split(100, 4) == [25, 25, 25, 25]

        dropped = lambda t, p: [t // p] * p
        short = lambda t, p: [t // p] * (p - 1)
        inflated = lambda t, p: [t // p + 1] * p
        self.assertTrue(passes_example(dropped))
        self.assertFalse(passes_example(short))
        self.assertFalse(passes_example(inflated))
        for split in (dropped, short, inflated):
            self.assertIsNotNone(split_violation(split))


class StateTransition(unittest.TestCase):
    def test_accepts_lifecycle(self):
        self.assertIsNone(refund_violation(next_status))

    def test_rejects_refund_without_payment(self):
        def broken(status, event):
            if event == "refund" and status == "cancelled":
                return "refunded"
            return next_status(status, event)

        self.assertEqual(refund_violation(broken), ("cancel", "refund"))


if __name__ == "__main__":
    unittest.main()
