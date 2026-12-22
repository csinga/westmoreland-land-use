# Development across Westmoreland

Pennsylvania, USA · 2026

A developed area can be a wooded subdivision, a commercial center or a dense corridor.

I kept development intensity in the classification and mapped it alongside forest and agriculture. Grouping the results by planning zone makes it possible to compare areas of different sizes and identify places where a single developed category would obscure the local mix.

[![Westmoreland County land use and land cover classes](https://csinga.github.io/previews/westmoreland.jpg)](https://csinga.github.io/media/westmoreland.png)

[Portfolio study](https://csinga.github.io/projects/westmoreland/) · [Plate 1](https://csinga.github.io/media/westmoreland.png)

## Reproducible example

The map above comes from my portfolio. I wrote the Python example below with synthetic inputs to make the method inspectable. Its output describes the sample only.

The western sample has 66.67% developed land and an estimated 41.67% impervious cover.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python intensity.py
python intensity.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](intensity.py) · [Tests](test_intensity.py)

## How it works

Provide a zone grid, cover grid and assumed impervious fractions for developed classes. All other named classes contribute to mapped area but receive zero impervious weight. Nulls exclude the cell. The weighted sum estimates impervious area for each zone and is divided by observed hectares.

## Interpretation and limits

Weights are illustrative. Substitute locally validated impervious fractions or a measured imperviousness product for quantitative work. Report missing area separately when comparing zones.

Author · Cedric Singa
