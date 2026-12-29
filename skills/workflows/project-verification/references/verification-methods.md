# Verification methods

## What each result means

| Method | Establishes | Does not establish |
| --- | --- | --- |
| Example tests | The sampled executions behaved as expected | Anything about other inputs |
| Property or simulation tests | The property held on the generated executions, reproducible from a seed | It holds beyond them, unless the input domain was enumerated |
| Model checking | The property holds in every reachable state of the stated finite model | The code matches the model, or larger bounds |
| Machine-checked proof | The stated property follows under the specified semantics and assumptions | The semantics, specification, or unmodeled parts are right |

None of these shows that a whole application is correct. Try property tests before a model or proof, and add one only when it can reach a failure the simpler check cannot.

## Options

- Property and stateful tests: [fast-check](https://fast-check.dev/docs/guides/model-based-testing/) or [Hypothesis](https://hypothesis.readthedocs.io/en/latest/stateful.html).
- Mutation: [StrykerJS](https://stryker-mutator.io/docs/stryker-js/incremental/), limited to the code under question.
- Lifecycles, concurrency, and retries: [TLA+ and TLC](https://lamport.azurewebsites.net/tla/tools.html), with `statechart` to draw states and counterexamples when installed. Keep implementation tests that check the abstraction.
- Lean 4 through [Code Proof](https://github.com/facebookresearch/code-proof) has three lanes. `breeze` hand-models a few functions and replays counterexamples on the real code. `flight` translates code into semantics tested against the language implementation, which stay incomplete, and can take days or weeks. `cert` covers C through CompCert semantics under explicit assumptions. Treat `breeze` as an optional, narrow experiment on pure deterministic functions: its passing proof is about the model, not the production function.

No external verifier is required to use this skill. Confirm current language support and prerequisites before proposing one.

## Accepting a formal artifact

Record the specification, source revision, trusted base, bounds, assumptions, covered and unsupported constructs, and cost. Replay counterexamples on the real code. Reject `sorry`, unexplained axioms, specifications that are trivially true, and properties weakened to obtain a pass.
