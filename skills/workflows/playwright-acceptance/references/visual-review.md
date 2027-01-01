# Independent visual review

Run it for a new or substantially changed screen, or when the user or project asks. Copy fixes and other small changes only need the captures checked in the main pass.

Start one fresh, read-only agent without inherited conversation. Give it only:

- what the user does on the screen;
- the project's UI guidance, if any;
- captures of the changed screens at the relevant widths, themes and states, on fictitious data, including the full page when it scrolls. Add the previous captures when they exist.

Leave out the builder's rationale, self-assessment and the list of intended fixes.

Ask it to judge the rendered screens, as the person using them:

1. Hierarchy: what is read first, and is it what the task needs?
2. Content: what repeats, explains the obvious or helps no decision? What needed information is missing or ambiguous?
3. Space and alignment: wasted height, uneven rhythm, misaligned or clipped elements, truncation.
4. Consistency with the project's guidance and neighboring screens.
5. Accessibility and interaction visible in the captures: contrast, target size, unclear controls, color as the only signal.

Each finding names the screen and state, what is seen, its effect on the user and the smallest correction, ordered by impact. No score, and an empty list is a valid answer. It must say what captures cannot show.

Confirm each finding on the capture. Fix the confirmed ones within the change's scope in one batch, recapture, and have the same reviewer check them once. Leave subjective choices and out-of-scope findings for the owner. If no fresh agent is available, say that the independent pass is missing.

Keyboard, focus, labels, contrast and overflow that a test can assert belong in the project's checks, not in this judgment.
