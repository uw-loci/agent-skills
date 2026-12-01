# Fiji Tier

Context for the `github.com/fiji` repositories. Fiji is the desktop application assembled from the SciJava and ImageJ tiers.

*Load alongside:* [fiji-ecosystem index](../fiji-ecosystem.md) (update-site split and the Java 8 and Java 21 channels), `../../languages/java.md`. The `imagej` and `scijava` tiers load with this one.

## Where to look for X

| Need / Subsystem | Repository / Source | Notes |
|---|---|---|
| **Fiji distribution** | [fiji/fiji](https://github.com/fiji/fiji) | Top-level Fiji assembly and distribution packaging. |

## Boundaries

- Keep changes here to assembly and packaging. Library behavior belongs in the `scijava` or `imagej` tier, per the upstream policy in the index.
