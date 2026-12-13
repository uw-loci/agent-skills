# Sequence Verifiable Units

Apply to multi-step work (migrations, refactors, sweeps) and to every git commit and pull request.

Order work into small, single-purpose units that each end in a verifiable, green state. Never advance to the next unit while the current check is red.

## Unit and commit structure

- Treat each unit as a bracket: known-good state, one focused change, run the check, proceed.
- Run the per-unit check even when edits are generated or automated.
- Scope each commit to one logical change. Keep every commit independently compilable with passing tests so git history stays bisectable.
- Order commits so the history proves itself: passing characterization test before a refactor, dead-code subtraction before reshape, and baseline measurement before optimization. For bug fixes, confirm the regression test fails before editing production code. Commit the regression test alongside its fix so no red commit enters history.

## Commit messages

Follow these rules unless the target repository enforces a different commit format (for example, Conventional Commits via commitlint):

- **Subject line.** Keep it to 50 characters or fewer. Use capitalized imperative mood (for example, `Add interactive demo skill`) with no trailing period.
- **Body.** Separate the subject from the body with one blank line. Wrap body lines at 72 characters. State concisely and accurately what changed and why. Do not repeat the diff line by line. Apply the prose rules in `/technical-writing` and `/unslop`.
- **Co-author trailer.** Separate trailers from the body with one blank line. Include a `Co-authored-by` trailer with the active coding assistant (or client), the actual human-readable model name, and the assistant's email in angle brackets. Never substitute a config alias such as `inherit` or `pro`. Update the assistant and model name whenever you commit from a different environment or model:

  ```text
  Co-authored-by: Antigravity IDE (Gemini 4 Neon) <antigravity@google.com>
  Co-authored-by: Claude Code (Claude Sonnet 4.6) <noreply@anthropic.com>
  ```
