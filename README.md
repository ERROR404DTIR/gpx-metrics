# GPX Metrics

Measure a GPX track locally without a map service or account.

<p align="center"><img src="assets/banner.svg" alt="GPX Metrics animated banner" width="100%"></p>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/Dependencies-stdlib-16A34A) ![License](https://img.shields.io/badge/License-MIT-8B5CF6)

## Why it exists

GPS exports are easy to collect but awkward to compare. This CLI extracts distance and elevation statistics from local GPX files; coordinates never leave your machine.

## Features

- Reads GPX track segments and route points.
- Calculates haversine distance and raw elevation gain/loss.
- Reports segment and point counts.
- Human-readable or JSON output.

## Run

Python 3.10+; no third-party packages.

```bash
python3 main.py hike.gpx
python3 main.py hike.gpx --json
python3 -m unittest discover -s tests -v
```

## Example

```text
Segments: 2
Points: 1284
Distance Km: 8.42
Elevation Gain M: 512.0
Elevation Loss M: 498.0
```

## Limitations

Distance uses haversine between consecutive points. Elevation gain/loss is an unsmoothed sum, so noisy GPS altitude can inflate it. This is not a map renderer or a fitness estimator.

## Layout

```text
main.py  tests/test_main.py  assets/banner.svg  LICENSE
```

MIT License. See [LICENSE](LICENSE).

More tools: [error404dt.ir](https://error404dt.ir).
