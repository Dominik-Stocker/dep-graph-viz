# dep-graph-viz

Visualize dependency trees and highlight vulnerable paths.

## Install

```bash
pip install dep-graph-viz
```

## Usage

```bash
# Generate SVG from requirements.txt
dep-graph-viz --file requirements.txt --output deps.svg

# Generate interactive HTML
dep-graph-viz --file package.json --output deps.html --format html

# Highlight vulnerable packages
dep-graph-viz --file requirements.txt --vulns vulns.json --output deps.svg
```

## License

MIT
