# Design a screen before coding it

## Visual contract

Find the project's UI guidance from its agent instructions and read it. Existing tokens, components and conventions win over any general taste.

If a product UI has none, or a redesign is intended, record a short one next to the code and link it from `AGENTS.md`, deriving it from the current screens and decisions:

- audience, main tasks, and the order of information they need;
- density and visual direction, in terms that rule something out;
- where tokens and components live, and rules for layout, themes and narrow screens that they do not already express;
- the owner's recurring corrections, and one or two screens the owner approved, if any.

Link to the design system instead of restating it. Borrow ideas from other products, not their identity.

## Before coding a new or substantially changed screen

State the user's main question or action, the information in order of importance, its grouping, and the states to handle: empty, loading, error, partial data, long labels, narrow and wide.

- Each fact appears once. Cut headings, sentences, badges and counters that repeat what the title, value or control already says.
- Give the space to the data or the action. Group with a card only when the content is a real unit.
- Keep what the user needs to trust a value: uncertainty, source, freshness, errors, accessible names.

Small changes reuse the existing pattern without this step. When the visual direction is open on a large change, show one compact option and get the owner's choice first.
