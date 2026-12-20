# Plate medium and plate brief

Read this whenever a learner asks by name for a plate, an infographic, a slide, or an image of an analysis. A notebook request gets a research notebook (`research-notebook.md`), not a plate.

## Choose the medium before designing

Claude has no raster image generation. For this output that matters little: a plate whose job is to carry an argument depends on exact type, exact grid and exact quadrant placement, which is where raster generation is weakest. Use raster generation only for the photographic, textural or illustrative layer, never for text or a named map. Choose by what the plate has to do.

| The plate is mostly | Build it as | Why |
| --- | --- | --- |
| A named map: Culture Map, Johari, Greimas | `scripts/render_map_table.py` (colored table, `--fragment --size presentation` inside a plate, or `--png`) | Coordinates are locked in code, so placement cannot drift, and each cell carries its color |
| A diagram: flow, migration, timeline, code contrast | HTML, rasterized to PNG | Type wraps and the learner receives a picture; use SVG only when an editable vector file is asked for |
| Type-led: modules, comparison, quote-and-caption | HTML, rasterized to PNG | CSS handles wrapping, grid, and hierarchy that hand-placed SVG text does not |
| Photographic, textural, or illustrative | The plate brief, for the learner's own image tool | Only raster generation can produce it |

Run `python3 scripts/render_plate.py --check` first. When it finds a rasterizer (wkhtmltoimage, or headless Chrome or Chromium), rasterize with `scripts/render_plate.py`, which writes a 1920x1080 PNG, run `scripts/check_plate.py` on it, then open the image and look at it for clipped copy, tiny labels and a hierarchy that carries the argument. Present the PNG only after both checks. When no rasterizer is found, say so in one line and deliver the HTML file; never describe a PNG that was not made. Offer the editable HTML beside the PNG when the learner will revise the plate. A plate is made only on request; lessons and passes stay in tables in the chat, and a notebook request produces an editable document, not a picture.

State the medium choice in one line when it is not obvious. Do not narrate the toolchain.

## SVG text has no wrapping

This applies only when a learner has asked for an SVG. Every line in an SVG plate is placed by hand. Long labels do not reflow, they overrun. Break copy into short lines before placing it, or build the plate in HTML instead. This is the most common failure in a first draft.

## The plate brief

When the plate needs raster generation, or when the learner will produce it in their own image tool, do not hand over a loose sentence. Produce this brief, which carries the analysis into the image rather than the topic.

```
PLATE BRIEF

Argument:        [one sentence the plate must make, not the subject it covers]
Epistemic status: [evidence | inference | speculation, and how the plate marks the difference]
Composition:     [the structure that performs the argument: opposition, migration,
                  sequence, asymmetry, cluster and outlier]
Modules:         [4 to 6, each with its role in the argument, not just its label]
Named map:       [map type and the four coordinates verbatim, or "none"]
Type:            [one title under 10 words; on-image copy under 120 words]
Palette:         warm white ground, black type, one accent used only where the argument turns
Format:          16:9, 1920 x 1080
Must not:        [the specific default this plate would otherwise fall into]
```

## The anti-dashboard test

The recurring failure is a hero object surrounded by module cards. That composition signifies the topic and leaves the argument unmade: swap the labels for another subject and the layout still works, which is the proof that it was carrying nothing.

Before rendering or handing over a brief, answer two questions.

If the modules were reordered, would the argument change? If not, the composition is a grid rather than a structure.

Could this layout host a different analysis without redrawing? If yes, the composition belongs to the template rather than to this reading.

Fix by making the structure carry the claim. Opposition wants two poles under tension. Migration wants a direction and a distance. Asymmetry wants unequal weight rendered as unequal space. A cluster with an outlier wants the outlier placed where the eye lands last.

## Marking the epistemic layers

The plate must keep sourced evidence, inference, and speculation distinguishable, because a visual flattens them faster than prose does. Use one consistent device: solid for evidenced, outlined for inferred, dotted or ghosted for speculative, with a small key. Do not mark them by color alone.
