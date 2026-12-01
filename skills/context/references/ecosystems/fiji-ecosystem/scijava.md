# SciJava Tier

Context for the `github.com/scijava` repositories: the shared plumbing (IoC and plugin discovery, Maven BOM, release scripts, UI and scripting) that ImageJ and Fiji build on.

*Load alongside:* [fiji-ecosystem index](../fiji-ecosystem.md) (update-site split, Ops trap, cross-tier rules), `../../languages/java.md` (primary stack), and `../../languages/python.md` for `scyjava`.

## Maven BOM and parent

- **BOM synchronization:** `scijava/pom-scijava` is the authoritative Bill of Materials kept in sync with `Fiji-latest`. Never inherit from the obsolete `fiji/pom-fiji`. Temporary version-property pins in a component's `pom.xml` are acceptable when a newly released dependency is not yet managed by a released `pom-scijava`; always remove obsolete pins whenever updating the `pom-scijava` parent version.
- **Parent chain:** `pom-scijava` inherits from `pom-scijava-base`, which holds the shared plugin configuration.

## Where to look for X

| Need / Subsystem | Repository / Source | Notes |
|---|---|---|
| **BOM and Maven parent** | [scijava/pom-scijava](https://github.com/scijava/pom-scijava) | Single source of truth for dependency versions across the stack. |
| **Release and CI automation** | [scijava/scijava-scripts](https://github.com/scijava/scijava-scripts) | Shared scripts for Maven releases, SemVer checks, and GitHub CI setup; new shared infra scripts belong here. |
| **Coding style** | [scijava/scijava-coding-style](https://github.com/scijava/scijava-coding-style) and [Coding Style Wiki](https://imagej.net/develop/coding-style) | Formatter config and SciJava naming and API guidelines. |
| **Inversion of Control (IoC) container and plugins** | [scijava/scijava-common](https://github.com/scijava/scijava-common) | `@Plugin`, `@Parameter`, `Context`, `Service`, module execution. |
| **Expression parsing** | [scijava/parsington](https://github.com/scijava/parsington) | Infix-to-postfix mathematical expression parser. |
| **SciJava Ops** | [scijava/scijava](https://github.com/scijava/scijava) | Redeveloped next-gen SciJava housing `scijava-ops` (graduated from archived `scijava/incubator`). Current Ops framework; see the Ops table in the index. |
| **Swing UI and Script Editor** | [scijava/scijava-ui-swing](https://github.com/scijava/scijava-ui-swing), [scijava/script-editor](https://github.com/scijava/script-editor) | Desktop UI plus `scijava/scripting-*` language plugin implementations. |
| **Java bootstrap** | [scijava/app-launcher](https://github.com/scijava/app-launcher) | Java bootstrap for the launcher layer. |
