# Fiji Tier

Context for the `github.com/fiji` repositories. Fiji is the desktop application assembled from the SciJava and ImageJ tiers.

*Load alongside:* [fiji-ecosystem index](../fiji-ecosystem.md) (update-site split and the Java 8 and Java 21 channels), `../../languages/java.md`. The `imagej` and `scijava` tiers load with this one.

## One application, many plugin repositories

The `fiji` organization has many repositories, but only [fiji/fiji](https://github.com/fiji/fiji) is the application. It assembles the components that ship with Fiji and packages the distribution.

Most other `fiji/*` repositories each hold one curated community plugin that ships with Fiji, such as [fiji/Trainable_Segmentation](https://github.com/fiji/Trainable_Segmentation) or [fiji/3D_Viewer](https://github.com/fiji/3D_Viewer). Each plugin repository builds and releases on its own schedule and has its own maintainers. Do not assume a change in one plugin repository affects `fiji/fiji` or another plugin.

Some plugins that ship with Fiji live outside this organization, such as `bigdataviewer/*` and `ijpb/MorphoLibJ`.

## Where to look for X

| Need / Subsystem | Repository / Source | Notes |
|---|---|---|
| **Fiji application** | [fiji/fiji](https://github.com/fiji/fiji) | Top-level Fiji assembly and distribution packaging. Its `pom.xml` lists the bundled components. |
| **Bundled plugins** | `fiji/<PluginName>` | One repository per plugin. Find the repository from the plugin's page on [imagej.net](https://imagej.net) or from the dependencies in `fiji/fiji`'s `pom.xml`. |

## Boundaries

- In `fiji/fiji`, keep changes to assembly and packaging.
- Fix plugin behavior in that plugin's own repository.
- Library behavior belongs in the `scijava` or `imagej` tier, per the upstream policy in the index.
