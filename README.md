# QGIS Style Palette Generator

Generate an original categorized point-layer QML style from field values and a two-color palette.

Category: GIS / cartography. Original MIT-licensed Python utility, independently installable on Windows, Linux and macOS. Inputs stay local. No service account, API key, analytics or remote upload is used.

## Install

Requires Python 3.11 or later.

```sh
git clone https://github.com/saadbarghouth2-blip/qgis-style-palette-generator.git
cd qgis-style-palette-generator
python -m venv .venv
```

Windows: `.venv/Scripts/python.exe -m pip install -e .`

Linux/macOS: `.venv/bin/python -m pip install -e .`

Activate that environment or replace `python` below with its interpreter. A console command named `qgis-style-palette-generator` is also installed. Each project has its own package namespace and can coexist with the other utilities.

## Example

The files in `examples/` are synthetic test fixtures. Copy them into a working directory and run:

```sh
python -m qgis_style_palette_generator categories.json --field group --output palette.qml
```

Use `python -m qgis_style_palette_generator --help` for every option. Outputs are not overwritten unless `--overwrite` is explicitly supplied. JSON and text tools accept `--output -` for standard output; CSV, directory and database outputs require a real path. Successful commands exit 0; malformed input or I/O errors exit 2. Validation commands additionally exit 1 when the report marks data invalid.

## Behavior and limits

Creates categorized SimpleMarker point symbology for QGIS 3.x; it is not a polygon or raster style. RGB interpolation is deterministic but not perceptually uniform. Category values must match the layer field. Generated style data and this generator are original; no third-party style assets are included.

These tools are designed for ordinary files that fit in local memory unless otherwise documented. They do not replace a full GIS, database or enterprise ETL platform. See `qgis_style_palette_generator/core.py` for the reusable Python API and its validations.

## Test

```sh
python -m unittest discover -s tests -v
```

Tests cover core behavior, edge cases and the documented CLI example. GitHub Actions runs on Windows and Linux. No private datasets or credentials are needed.

## License and data

[MIT License](LICENSE). Preserve the license notice when redistributing code. Dependencies retain their own licenses. The code license does not grant rights to third-party input data; examples here are original synthetic fixtures.
