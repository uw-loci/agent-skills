# Fiji / ImageJ / SciJava Development Context

Context guide for the multi-org **Fiji / ImageJ / SciJava / ImgLib2 / SCIFIO / Appose** bioimage software stack, which converges into the Fiji desktop application and its Python bridges.

*Load alongside:* `../languages/java.md` (when the repo tracks a `pom.xml`) and `../languages/python.md` (for `pyimagej`, `scyjava`, `appose-python`, or `scikit-ops`).

This index loads for every Fiji-ecosystem repo. Per-org depth lives in the tier files under `fiji-ecosystem/`.

## Scope and triggers

Use this guide when working in or referencing repositories under `github.com/scijava`, `github.com/imglib`, `github.com/scifio`, `github.com/imagej`, `github.com/fiji`, or `github.com/apposed` (Fiji, ImageJ 1.x or ImageJ2, SciJava, ImgLib2, SCIFIO, PyImageJ, ScyJava, Appose, Jaunch, jgo, SciJava Ops, or `scikit-ops`).

## Architecture and layering

```text
Fiji Application (fiji/fiji)  +  Update Sites (Fiji stable [Java 8] vs. Fiji-latest [Java 21+])
  ├── Launchers & Updater:  apposed/jaunch (native) | scijava/app-launcher | imagej/imagej-updater
  ├── Desktop UI & Scripts: scijava-ui-swing | imagej-ui-swing | scijava/script-editor
  ├── ImageJ2 & IJ1 Bridge: imagej/imagej2 | imagej-common | imagej-legacy + ij1-patcher -> imagej/imagej (IJ 1.x)
  ├── Ops Ecosystem (3 generations, see below):
  │     imagej/imagej-ops (legacy) | scijava/scijava (SciJava Ops) | apposed/scikit-ops (+ fiji-skopkit)
  ├── Data & I/O Layers:    imglib/imglib2 (+ algorithm/roi/cache/unsafe) | scifio/scifio (+ bf-compat -> ome/bio-formats)
  ├── IoC & BOM Foundation: scijava/scijava-common | scijava/pom-scijava (BOM) | scijava/scijava-scripts
  └── Python / IPC Bridges: imagej/pyimagej + scijava/scyjava + apposed/jgo (in-process JVM)
                            apposed/appose (-java / -python) (interprocess shared-memory workers)
```

## Critical invariants

### 1. Update-site and Java version split (DO NOT MIX)

See [ImageJ List of Update Sites](https://imagej.net/list-of-update-sites/):

- **Stable (Java 8 End-of-Life release):** Built from the `ImageJ` + `Java-8` + `Fiji` update sites. Code targeting this channel must stay **Java 8 compatible**.
- **Active development (`Fiji-latest`):** Tracks **Java 21+**. BOM rules live in the [scijava tier](fiji-ecosystem/scijava.md).

### 2. The three Ops frameworks (common agent trap)

| Framework | Repository | Role and status |
|---|---|---|
| **ImageJ Ops** | [imagej/imagej-ops](https://github.com/imagej/imagej-ops) | Original Java ops framework; now **largely archived and maintenance-only**. |
| **SciJava Ops** | [scijava/scijava](https://github.com/scijava/scijava) | Redeveloped next-gen SciJava (future SciJava 2/3 direction) housing `scijava-ops` (graduated from archived `scijava/incubator`). |
| **scikit-ops** | [apposed/scikit-ops](https://github.com/apposed/scikit-ops) | Appose-powered layer (`skop` + `opspec` + isolated `pixi.toml` environments) unifying **algorithm and host environment** so one runtime can call algorithms with conflicting dependencies; connects to Fiji via `apposed/fiji-skopkit` and napari via `apposed/napari-skopkit`. |

## Cross-tier services and leaf projects

| Need / Subsystem | Repository / Source | Notes |
|---|---|---|
| **Core N-D arrays and math** | [imglib/imglib2](https://github.com/imglib/imglib2) | Plus `imglib2-algorithm`, `imglib2-roi`, `imglib2-cache`, `imglib2-unsafe` (> `Integer.MAX_VALUE` arrays). Standalone: its POM declares only test-scope dependencies, and `imagej-common` and `scifio` depend on it. No tier file. |
| **Native launcher** | [apposed/jaunch](https://github.com/apposed/jaunch) | Began as Fiji's launcher. Declares no dependencies beyond platform libraries. Not part of the SciJava tier. No tier file. |
| **Python and IPC bridges** | [imagej/pyimagej](https://github.com/imagej/pyimagej), [scijava/scyjava](https://github.com/scijava/scyjava), [apposed/jgo](https://github.com/apposed/jgo), [apposed/appose](https://github.com/apposed/appose) | In-process JVM access (`pyimagej`, `scyjava`, `jgo`) compared with zero-copy interprocess workers (`appose-java` and `appose-python`). Crosses tiers, so it lives here. |
| **Search, Javadoc, and LOCI Guides** | [search.imagej.net](https://search.imagej.net/), [javadoc.scijava.org](https://javadoc.scijava.org/), [uw-loci.github.io](https://uw-loci.github.io/) | Cross-repo code search, central live API Javadoc, and UW-LOCI philosophy and debugging articles. |
| **Community Channels** | [forum.image.sc](https://forum.image.sc/) and [imagesc.zulipchat.com](https://imagesc.zulipchat.com/) | Public user and community support forum and live or async developer chat. |

## Tiers

| Tier | Scope | File |
|---|---|---|
| `scijava` | `scijava/*`: shared plumbing, Maven BOM, UI and scripting | [scijava.md](fiji-ecosystem/scijava.md) |
| `imagej` | `imagej/*` and `scifio/*`: ImageJ 1.x, ImageJ2, SCIFIO | [imagej.md](fiji-ecosystem/imagej.md) |
| `fiji` | `fiji/*`: the Fiji application (`fiji/fiji`) and individual bundled plugins | [fiji.md](fiji-ecosystem/fiji.md) |

The context catalog loads tiers from repo triggers and companion lists. Task hint, not a loader rule: if a change depends on a repo in another tier (check `pom.xml`), read that tier too.

## Upstream policy and contribution boundaries

- All `scijava`, `imglib`, `scifio`, `imagej`, `fiji`, and `apposed` repos are community open-source projects (mostly BSD-2-Clause or permissive licenses, with IJ 1.x in the public domain and select GPL plugins in Fiji).
- Keep PRs tightly scoped to the repo that actually owns the responsibility in the table above; avoid cross-repo hacks or version pins that fight `pom-scijava`.
