# Verify Against Ground Truth

Apply when implementing, modifying, or testing scientific algorithms, numerical methods, image-analysis routines, or statistical pipelines.

A passing unit test proves only that the code agrees with the test. When an agent writes both the algorithm and the expected values, tests become tautological or arbitrary and hide scientific errors.

- **Use an external reference oracle.** Derive expected outputs from an analytical or closed-form solution (exact synthetic phantoms or known mathematical identities), a published benchmark, a curated reference dataset, or an established reference implementation. Justify numerical tolerances from the math or domain, never by loosening them until a test passes.
- **Treat invariants as necessary, not sufficient.** Symmetry, conservation, monotonicity, and boundary checks catch real defects, but they do not prove numerical accuracy on their own.
- **Never copy outputs from the code under test.** Do not run a new implementation, inspect its numbers, and paste them into assertions as expected values.
- **Pause for domain-expert sign-off when no reference exists.** State plainly that automated checks verify only execution or basic invariants, present concrete sample outputs, and ask someone with domain knowledge to confirm correctness before claiming the algorithm is valid.
- **Separate equivalence from correctness.** During a refactor, characterization tests against the previous implementation prove that behavior did not drift. They do not prove that the baseline algorithm is scientifically correct.
