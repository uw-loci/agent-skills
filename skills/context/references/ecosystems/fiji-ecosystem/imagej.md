# ImageJ Tier

Context for the `github.com/imagej` and `github.com/scifio` repositories: ImageJ 1.x, the ImageJ2 application layer, and the SCIFIO image I/O library.

*Load alongside:* [fiji-ecosystem index](../fiji-ecosystem.md) (Ops trap, Java split, cross-tier rules), `../../languages/java.md`, and `../../languages/python.md` for `pyimagej`.

## Dependency direction

- `imagej-common` depends on `imglib2` and `scijava-common`.
- `scifio` depends on `imagej-common` and `imglib2`.

## Where to look for X

| Need / Subsystem | Repository / Source | Notes |
|---|---|---|
| **ImageJ 1.x and IJ2 core** | [imagej/imagej](https://github.com/imagej/imagej), [imagej/imagej2](https://github.com/imagej/imagej2), [imagej/imagej-common](https://github.com/imagej/imagej-common) | IJ 1.x upstream, IJ2 application layer, and IJ2 `Dataset` data model. |
| **IJ 1.x compatibility layer** | [imagej/imagej-legacy](https://github.com/imagej/imagej-legacy) and [imagej/ij1-patcher](https://github.com/imagej/ij1-patcher) | Bridges IJ 1.x and IJ2; bytecode-level IJ1 patching lives in `ij1-patcher`. |
| **Swing UI** | [imagej/imagej-ui-swing](https://github.com/imagej/imagej-ui-swing) | ImageJ2 desktop UI. |
| **Updater** | [imagej/imagej-updater](https://github.com/imagej/imagej-updater) | Update sites. |
| **ImageJ Ops (legacy)** | [imagej/imagej-ops](https://github.com/imagej/imagej-ops) | Original Java ops framework; largely archived and maintenance-only. See the Ops table in the index. |
| **Image I/O** | [scifio/scifio](https://github.com/scifio/scifio) | Plus `scifio-bf-compat` (bridging to `ome/bio-formats`), `scifio-lifesci`, `scifio-labeling`. |
| **Documentation / Wiki** | [imagej/imagej.github.io](https://github.com/imagej/imagej.github.io) | Public ImageJ / Fiji / SciJava documentation site ([imagej.net/develop/](https://imagej.net/develop/)). |
